using B2CAppKit;

var repoRoot = FindRepoRoot();
var tests = new (string Name, Func<Task> Run)[]
{
    ("Catalog loads exactly 107 unique applications", CatalogLoads107Profiles),
    ("Every application has a diagram and editable source", EveryProfileHasDiagramFiles),
    ("Diagram paths cannot escape the diagram directory", DiagramPathCannotEscape),
    ("Read-only applications complete without approval", ReadOnlyCompletesWithoutApproval),
    ("Transactional applications stop for approval", TransactionStopsForApproval),
    ("Approved transactions complete", ApprovedTransactionCompletes),
    ("All 107 applications pass an execution smoke test", AllApplicationsExecute),
};

var failures = new List<string>();
foreach (var test in tests)
{
    try
    {
        await test.Run();
        Console.WriteLine($"PASS {test.Name}");
    }
    catch (Exception exception)
    {
        failures.Add($"FAIL {test.Name}: {exception.Message}");
    }
}
foreach (var failure in failures) Console.Error.WriteLine(failure);
return failures.Count == 0 ? 0 : 1;

Task CatalogLoads107Profiles()
{
    var profiles = AppCatalog.Load(repoRoot);
    Assert.Equal(107, profiles.Count);
    Assert.SequenceEqual(Enumerable.Range(1, 107), profiles.Select(profile => profile.Id));
    Assert.Equal(107, profiles.Select(profile => profile.Slug).Distinct(StringComparer.Ordinal).Count());
    return Task.CompletedTask;
}

Task EveryProfileHasDiagramFiles()
{
    foreach (var profile in AppCatalog.Load(repoRoot))
    {
        Assert.True(File.Exists(Path.Combine(repoRoot, profile.DiagramPath)), $"Missing diagram for {profile.Id}");
        Assert.True(File.Exists(Path.Combine(repoRoot, profile.DiagramSourcePath)), $"Missing source for {profile.Id}");
        Assert.True(profile.Flow.Count >= 2, $"Flow too short for {profile.Id}");
        Assert.True(profile.Tools.Count >= 1, $"No tools for {profile.Id}");
    }
    return Task.CompletedTask;
}

Task DiagramPathCannotEscape()
{
    var valid = AppCatalog.Load(repoRoot).First();
    Assert.True(File.Exists(ProfilePaths.ResolveDiagram(repoRoot, valid)), "Valid diagram did not resolve");
    var malicious = valid with { DiagramPath = "../../README.md" };
    try
    {
        ProfilePaths.ResolveDiagram(repoRoot, malicious);
        throw new InvalidOperationException("Traversal path was accepted");
    }
    catch (InvalidDataException)
    {
        return Task.CompletedTask;
    }
}

async Task ReadOnlyCompletesWithoutApproval()
{
    var profile = AppCatalog.Load(repoRoot).First(item => !item.RequiresApproval);
    var result = await new WorkflowEngine().RunAsync(profile, new RunRequest("Explain the available options", false));
    Assert.Equal(RunStatus.Completed, result.Status);
    Assert.Equal(8, result.Trace.Count);
}

async Task TransactionStopsForApproval()
{
    var profile = AppCatalog.Load(repoRoot).First(item => item.RequiresApproval);
    var result = await new WorkflowEngine().RunAsync(profile, new RunRequest("Perform the requested action", false));
    Assert.Equal(RunStatus.NeedsApproval, result.Status);
    Assert.Equal(6, result.Trace.Count);
}

async Task ApprovedTransactionCompletes()
{
    var profile = AppCatalog.Load(repoRoot).First(item => item.RequiresApproval);
    var result = await new WorkflowEngine().RunAsync(profile, new RunRequest("Perform the requested action", true));
    Assert.Equal(RunStatus.Completed, result.Status);
    Assert.Equal(8, result.Trace.Count);
}

async Task AllApplicationsExecute()
{
    var engine = new WorkflowEngine();
    foreach (var profile in AppCatalog.Load(repoRoot))
    {
        var result = await engine.RunAsync(profile, new RunRequest($"Demo request for {profile.Name}", true));
        Assert.Equal(RunStatus.Completed, result.Status, $"App {profile.Id}");
        Assert.Equal(8, result.Trace.Count, $"App {profile.Id} trace");
    }
}

static string FindRepoRoot()
{
    var current = new DirectoryInfo(AppContext.BaseDirectory);
    while (current is not null)
    {
        if (File.Exists(Path.Combine(current.FullName, "README.md")) && Directory.Exists(Path.Combine(current.FullName, "apps")))
            return current.FullName;
        current = current.Parent;
    }
    throw new InvalidOperationException("Repository root not found");
}

static class Assert
{
    public static void Equal<T>(T expected, T actual, string? context = null)
    {
        if (!EqualityComparer<T>.Default.Equals(expected, actual))
            throw new InvalidOperationException($"{context ?? "Value"}: expected {expected}, got {actual}");
    }

    public static void True(bool value, string message)
    {
        if (!value) throw new InvalidOperationException(message);
    }

    public static void SequenceEqual<T>(IEnumerable<T> expected, IEnumerable<T> actual)
    {
        if (!expected.SequenceEqual(actual)) throw new InvalidOperationException("Sequences differ");
    }
}
