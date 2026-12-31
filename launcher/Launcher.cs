// Starts Banners of the Sultan on the original Medieval II: Total War. Does the same as "Banners of the Sultan.bat".
using System;
using System.Diagnostics;
using System.IO;
using System.Reflection;
using System.Windows.Forms;

[assembly: AssemblyTitle("Banners of the Sultan")]
[assembly: AssemblyProduct("Banners of the Sultan")]
[assembly: AssemblyDescription("Launcher for the Banners of the Sultan mod")]
[assembly: AssemblyVersion("0.5.0.0")]

static class Launcher
{
    const string Mod = @"mods\banners_of_the_sultan";
    const string Title = "Banners of the Sultan";

    // Copies the unmodified game files the mod needs. Files that already exist are never overwritten.
    static void FillIn(string root, string folder, params string[] skip)
    {
        string from = Path.Combine(root, "data", folder), to = Path.Combine(root, Mod, "data", folder);
        if (!Directory.Exists(from)) return;
        Directory.CreateDirectory(to);
        foreach (string file in Directory.GetFiles(from))
        {
            if (Array.IndexOf(skip, Path.GetExtension(file).ToLowerInvariant()) >= 0) continue;
            string target = Path.Combine(to, Path.GetFileName(file));
            if (!File.Exists(target)) File.Copy(file, target);
        }
    }

    [STAThread]
    static int Main(string[] args)
    {
        try
        {
            string root = AppDomain.CurrentDomain.BaseDirectory;
            string game = Path.Combine(root, "medieval2.exe"), cfg = Mod + @"\banners_of_the_sultan.cfg";
            if (!File.Exists(game) || !File.Exists(Path.Combine(root, cfg)))
            {
                MessageBox.Show("Put this file and the \"mods\" folder in your Medieval II Total War folder, next to medieval2.exe, then run it again.",
                    Title, MessageBoxButtons.OK, MessageBoxIcon.Warning);
                return 1;
            }
            FillIn(root, @"world\maps\base", ".rwm");
            FillIn(root, @"world\maps\campaign\imperial_campaign", ".psd", ".rwm");
            if (args.Length > 0 && args[0] == "setup") return 0;

            ProcessStartInfo start = new ProcessStartInfo(game, "@" + cfg);
            start.WorkingDirectory = root;
            start.UseShellExecute = false;
            start.EnvironmentVariables["SteamAppId"] = "4700";
            start.EnvironmentVariables["SteamGameId"] = "4700";
            Process.Start(start);
            return 0;
        }
        catch (Exception e)
        {
            MessageBox.Show("The mod could not be started.\n\n" + e.Message, Title, MessageBoxButtons.OK, MessageBoxIcon.Error);
            return 1;
        }
    }
}
