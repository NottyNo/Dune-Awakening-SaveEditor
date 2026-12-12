// Exports game assets to FModel-style JSON (one array of exports per package).
// Usage: PakExport <Paks dir> <mappings.usmap> <output dir> <native dll dir> <path prefix>...
using CUE4Parse.Compression;
using CUE4Parse.Encryption.Aes;
using CUE4Parse.FileProvider;
using CUE4Parse.MappingsProvider.Usmap;
using CUE4Parse.UE4.Objects.Core.Misc;
using CUE4Parse.UE4.Versions;
using Newtonsoft.Json;

if (args.Length < 5)
{
    Console.Error.WriteLine("Usage: PakExport <Paks dir> <usmap> <output dir> <native dll dir> <prefix>...");
    return 2;
}
var (paks, usmap, output, native) = (args[0], args[1], args[2], args[3]);
var prefixes = args[4..];

OodleHelper.Initialize(Path.Combine(native, OodleHelper.OodleFileName));
ZlibHelper.Initialize(Path.Combine(native, ZlibHelper.DllName));

// Key/value struct types of TMaps the game's unversioned data cannot describe (copied from FModel's
// settings for this game); without them maps such as crafting Outcome/Ingredients come out null.
var mapTypes = JsonConvert.DeserializeObject<Dictionary<string, KeyValuePair<string?, string?>>>(
    File.ReadAllText(Path.Combine(AppContext.BaseDirectory, "map_struct_types.json")))!;
var provider = new DefaultFileProvider(paks, SearchOption.TopDirectoryOnly,
    new VersionContainer(EGame.GAME_DuneAwakening, mapStructTypesOverrides: mapTypes),
    StringComparer.OrdinalIgnoreCase);
provider.MappingsContainer = new FileUsmapTypeMappingsProvider(usmap);
provider.Initialize();
provider.SubmitKey(new FGuid(), new FAesKey(new byte[32])); // the game uses no AES key
provider.PostMount();

int done = 0, failed = 0;
foreach (var file in provider.Files.Values)
{
    if (file.Extension != "uasset" && file.Extension != "umap") continue;
    if (!prefixes.Any(p => file.Path.StartsWith(p, StringComparison.OrdinalIgnoreCase))) continue;
    try
    {
        var package = provider.LoadPackage(file);
        var json = JsonConvert.SerializeObject(package.GetExports(), Formatting.Indented);
        var target = Path.Combine(output, Path.ChangeExtension(file.Path, ".json"));
        Directory.CreateDirectory(Path.GetDirectoryName(target)!);
        File.WriteAllText(target, json);
        done++;
    }
    catch (Exception e)
    {
        failed++;
        Console.Error.WriteLine($"FAILED {file.Path}: {e.Message}");
    }
}
Console.WriteLine($"Exported {done} packages, {failed} failed.");
return failed == 0 ? 0 : 1;
