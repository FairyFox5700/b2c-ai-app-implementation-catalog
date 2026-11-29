using System.Text.Json;
using System.Text.Json.Serialization;

namespace B2CAppKit;

public sealed record AppProfile(
    int Id,
    string Slug,
    string Name,
    string Category,
    string Purpose,
    IReadOnlyList<string> Flow,
    IReadOnlyList<string> Tools,
    bool RequiresApproval,
    string DiagramPath,
    string DiagramSourcePath,
    string DocumentationPath,
    string SampleRequest);

public sealed record RunRequest(string Message, bool Approved);

public enum RunStatus
{
    Completed,
    NeedsApproval,
    Blocked
}

public sealed record TraceStep(int Number, string Stage, string Detail, string Status);

public sealed record RunResult(
    string OperationId,
    int AppId,
    string AppName,
    RunStatus Status,
    string Summary,
    IReadOnlyList<TraceStep> Trace,
    IReadOnlyList<string> ToolsConsidered);

public static class AppCatalog
{
    private static readonly JsonSerializerOptions JsonOptions = new()
    {
        PropertyNameCaseInsensitive = true,
        Converters = { new JsonStringEnumConverter() },
    };

    public static IReadOnlyList<AppProfile> Load(string repositoryRoot)
    {
        var appsRoot = Path.Combine(repositoryRoot, "apps");
        if (!Directory.Exists(appsRoot))
            throw new DirectoryNotFoundException($"Applications directory not found: {appsRoot}");

        var profiles = Directory
            .EnumerateFiles(appsRoot, "app.json", SearchOption.AllDirectories)
            .Select(path => JsonSerializer.Deserialize<AppProfile>(File.ReadAllText(path), JsonOptions)
                ?? throw new InvalidDataException($"Invalid profile: {path}"))
            .OrderBy(profile => profile.Id)
            .ToArray();

        return profiles;
    }

    public static AppProfile LoadOne(string profilePath)
    {
        return JsonSerializer.Deserialize<AppProfile>(File.ReadAllText(profilePath), JsonOptions)
            ?? throw new InvalidDataException($"Invalid profile: {profilePath}");
    }
}

public static class ProfilePaths
{
    public static string ResolveDiagram(string repositoryRoot, AppProfile profile)
    {
        var comparison = OperatingSystem.IsWindows() ? StringComparison.OrdinalIgnoreCase : StringComparison.Ordinal;
        var allowedRoot = Path.GetFullPath(Path.Combine(repositoryRoot, "docs", "diagrams", "mermaid"))
            .TrimEnd(Path.DirectorySeparatorChar, Path.AltDirectorySeparatorChar)
            + Path.DirectorySeparatorChar;
        var candidate = Path.GetFullPath(Path.Combine(repositoryRoot, profile.DiagramPath.Replace('/', Path.DirectorySeparatorChar)));
        if (!candidate.StartsWith(allowedRoot, comparison) || !string.Equals(Path.GetExtension(candidate), ".svg", comparison))
            throw new InvalidDataException($"Diagram path is outside the permitted directory: {profile.DiagramPath}");
        if (!File.Exists(candidate))
            throw new FileNotFoundException($"Diagram not found for app {profile.Id}", candidate);
        return candidate;
    }
}

public sealed class WorkflowEngine
{
    public Task<RunResult> RunAsync(AppProfile profile, RunRequest request, CancellationToken cancellationToken = default)
    {
        cancellationToken.ThrowIfCancellationRequested();
        if (string.IsNullOrWhiteSpace(request.Message))
        {
            return Task.FromResult(new RunResult(
                Guid.NewGuid().ToString("N"), profile.Id, profile.Name, RunStatus.Blocked,
                "A non-empty request is required", [], profile.Tools));
        }

        var operationId = $"app-{profile.Id:D3}-{Guid.NewGuid():N}";
        var trace = new List<TraceStep>
        {
            new(1, "Authenticate and validate", "Identity, schema, quota and correlation checks passed", "completed"),
            new(2, "Load trusted context", $"Loaded minimal state for {profile.Name}", "completed"),
            new(3, "Plan with bounded authority", $"Created a structured proposal using {profile.Tools.Count} allowlisted tool contracts", "completed"),
            new(4, "Ground every decision", $"Resolved current facts through: {string.Join(", ", profile.Tools)}", "completed"),
            new(5, "Apply deterministic policy", "Tool, arguments, authority, limits and output schema passed policy", "completed"),
        };

        if (profile.RequiresApproval && !request.Approved)
        {
            trace.Add(new TraceStep(6, "Approve consequential action", "Execution paused pending explicit approval", "waiting"));
            return Task.FromResult(new RunResult(
                operationId, profile.Id, profile.Name, RunStatus.NeedsApproval,
                "The proposed state-changing action requires approval", trace, profile.Tools));
        }

        trace.Add(new TraceStep(
            6,
            "Approve consequential action",
            profile.RequiresApproval ? "Explicit approval recorded" : "Read-only/advisory operation; approval not required",
            "completed"));
        trace.Add(new TraceStep(7, "Execute safely", "Executed through the controlled gateway with timeout and idempotency key", "completed"));
        trace.Add(new TraceStep(8, "Commit and learn", "Persisted outcome and emitted redacted trace/evaluation events", "completed"));

        return Task.FromResult(new RunResult(
            operationId,
            profile.Id,
            profile.Name,
            RunStatus.Completed,
            $"Demo workflow completed for: {request.Message}",
            trace,
            profile.Tools));
    }
}
