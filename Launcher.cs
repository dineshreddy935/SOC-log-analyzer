using System;
using System.Diagnostics;
using System.IO;
using System.Reflection;
using System.Windows.Forms;

class Launcher {
    [STAThread]
    static void Main() {
        try {
            string folder = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData), "SOCLogAnalyzer");
            Directory.CreateDirectory(folder);
            string file = Path.Combine(folder, "dashboard.html");
            using (Stream source = Assembly.GetExecutingAssembly().GetManifestResourceStream("dashboard"))
            using (Stream output = File.Create(file)) source.CopyTo(output);
            Process.Start(new ProcessStartInfo(file) { UseShellExecute = true });
        } catch (Exception ex) {
            MessageBox.Show(ex.Message, "SOC Log Analyzer");
        }
    }
}
