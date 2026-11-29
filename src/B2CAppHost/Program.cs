using System.Text.Json.Serialization;
using B2CAppKit;

var profilePath = GetOption(args, "--profile")
    ?? throw new ArgumentException("Pass --profile <path-to-app.json>");
profilePath = Path.GetFullPath(profilePath);
var repositoryRoot = FindRepositoryRoot(Path.GetDirectoryName(profilePath)!);
var profile = AppCatalog.LoadOne(profilePath);
var diagramPath = ProfilePaths.ResolveDiagram(repositoryRoot, profile);
var engine = new WorkflowEngine();

var builder = WebApplication.CreateBuilder(args);
builder.Services.ConfigureHttpJsonOptions(options =>
    options.SerializerOptions.Converters.Add(new JsonStringEnumConverter()));
var app = builder.Build();

app.MapGet("/health", () => Results.Ok(new { status = "healthy", app = profile.Slug }));
app.MapGet("/api/profile", () => Results.Ok(profile));
app.MapPost("/api/run", async (RunRequest request, CancellationToken cancellationToken) =>
    Results.Ok(await engine.RunAsync(profile, request, cancellationToken)));
app.MapGet("/diagram.svg", () =>
{
    return Results.File(diagramPath, "image/svg+xml");
});
app.MapGet("/", () => Results.Content(BuildHtml(profile), "text/html"));

Console.WriteLine($"Running app {profile.Id}: {profile.Name}");
Console.WriteLine($"Profile: {profilePath}");
await app.RunAsync();

static string? GetOption(string[] args, string name)
{
    for (var index = 0; index < args.Length - 1; index++)
        if (string.Equals(args[index], name, StringComparison.OrdinalIgnoreCase))
            return args[index + 1];
    return null;
}

static string FindRepositoryRoot(string start)
{
    var current = new DirectoryInfo(start);
    while (current is not null)
    {
        if (File.Exists(Path.Combine(current.FullName, "README.md")) && Directory.Exists(Path.Combine(current.FullName, "docs")))
            return current.FullName;
        current = current.Parent;
    }
    throw new DirectoryNotFoundException("Repository root not found");
}

static string BuildHtml(AppProfile profile)
{
    var safeName = System.Net.WebUtility.HtmlEncode(profile.Name);
    var safeCategory = System.Net.WebUtility.HtmlEncode(profile.Category);
    var safePurpose = System.Net.WebUtility.HtmlEncode(profile.Purpose);
    var safeSample = System.Net.WebUtility.HtmlEncode(profile.SampleRequest);
    var approvalDisplay = profile.RequiresApproval ? "block" : "none";
    return $$$"""
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{{{safeName}}}</title>
<style>
:root{color-scheme:light dark;font-family:Inter,system-ui,sans-serif}body{max-width:1180px;margin:0 auto;padding:24px;background:#07111f;color:#e5edf7}header,section{background:#101d2e;border:1px solid #26384d;border-radius:14px;padding:20px;margin-bottom:18px}h1{margin:.2rem 0}.muted{color:#9eb0c4}.grid{display:grid;grid-template-columns:1fr 1fr;gap:18px}@media(max-width:850px){.grid{grid-template-columns:1fr}}textarea{width:100%;min-height:110px;padding:12px;border-radius:8px;border:1px solid #3b5068;background:#081421;color:#fff;box-sizing:border-box}button{background:#22c55e;color:#052e16;border:0;padding:11px 18px;border-radius:8px;font-weight:700;cursor:pointer}img{width:100%;background:#fff;border-radius:10px}pre{white-space:pre-wrap;background:#07111f;padding:14px;border-radius:8px;max-height:520px;overflow:auto}.approval{display:{{{approvalDisplay}}};margin:12px 0}.badge{display:inline-block;background:#163653;color:#a7d8ff;padding:4px 9px;border-radius:999px;margin-right:6px}
</style>
</head>
<body>
<header><span class="badge">App {{{profile.Id}}}</span><span class="badge">{{{safeCategory}}}</span><h1>{{{safeName}}}</h1><p>{{{safePurpose}}}</p><p class="muted">Deterministic local demo; live provider and domain adapters are intentionally replaceable.</p></header>
<div class="grid"><section><h2>Try the application</h2><textarea id="message">{{{safeSample}}}</textarea><label class="approval"><input id="approved" type="checkbox"> Approve the consequential action</label><p><button id="run">Run workflow</button></p><pre id="result">The eight-stage execution trace will appear here.</pre></section><section><h2>Architecture</h2><img src="/diagram.svg" alt="{{{safeName}}} architecture diagram"></section></div>
<section><h2>How the parts work together</h2><ol><li>Authenticate and validate the request.</li><li>Load minimal trusted context.</li><li>Produce a structured proposal using allowlisted tools.</li><li>Ground decisions in current domain data.</li><li>Apply deterministic policy and schema checks.</li><li>Request approval for consequential actions.</li><li>Execute through an idempotent controlled gateway.</li><li>Persist the outcome and emit redacted audit/evaluation events.</li></ol></section>
<script>
document.querySelector('#run').addEventListener('click',async()=>{const result=document.querySelector('#result');result.textContent='Running…';try{const response=await fetch('/api/run',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({message:document.querySelector('#message').value,approved:document.querySelector('#approved').checked})});result.textContent=JSON.stringify(await response.json(),null,2)}catch(error){result.textContent=String(error)}})
</script></body></html>
""";
}
