using System; using System.Drawing; using System.Drawing.Drawing2D; using System.Runtime.InteropServices; using System.Diagnostics; using System.IO; using System.Net; using System.Windows.Forms;
using Microsoft.Web.WebView2.WinForms; using Microsoft.Web.WebView2.Core;
[assembly: System.Reflection.AssemblyVersion("0.51.7.0")]
[assembly: System.Reflection.AssemblyFileVersion("0.51.7.0")]
[assembly: System.Reflection.AssemblyProduct("CROMAVEU Studio")]
class RoundedWindow : Form {
 [DllImport("user32.dll")] static extern bool ReleaseCapture();
 [DllImport("user32.dll")] static extern IntPtr SendMessage(IntPtr h,int m,IntPtr w,IntPtr l);
 public RoundedWindow(){FormBorderStyle=FormBorderStyle.None; BackColor=Color.FromArgb(35,23,53);MinimumSize=new Size(1024,720);Resize+=delegate{Round();};}
 public void Round(){if(WindowState==FormWindowState.Maximized){Region=null;return;} int d=26;using(var g=new GraphicsPath()){int w=ClientSize.Width,h=ClientSize.Height;if(w<d||h<d)return;g.AddArc(0,0,d,d,180,90);g.AddArc(w-d,0,d,d,270,90);g.AddLine(w,h,w,h);g.AddLine(w,h,0,h);g.AddLine(0,h,0,d/2);g.CloseFigure();var previous=Region;Region=new Region(g);if(previous!=null)previous.Dispose();}}
 public void Drag(MouseEventArgs e){if(e.Button==MouseButtons.Left&&WindowState!=FormWindowState.Maximized){ReleaseCapture();SendMessage(Handle,0xA1,(IntPtr)2,IntPtr.Zero);}}
 public void DragFromContent(){if(WindowState!=FormWindowState.Maximized){ReleaseCapture();SendMessage(Handle,0xA1,(IntPtr)2,IntPtr.Zero);}}
 public void Toggle(){WindowState=WindowState==FormWindowState.Maximized?FormWindowState.Normal:FormWindowState.Maximized;Round();}
 protected override void WndProc(ref Message m){base.WndProc(ref m);if(m.Msg==0x84&&WindowState==FormWindowState.Normal&&m.Result==(IntPtr)1){Point c=PointToClient(new Point(unchecked((short)(long)m.LParam),unchecked((short)((long)m.LParam>>16))));bool l=c.X<7,r=c.X>ClientSize.Width-8,t=c.Y<7,b=c.Y>ClientSize.Height-8;int hit=t?(l?13:r?14:12):b?(l?16:r?17:15):l?10:r?11:1;m.Result=(IntPtr)hit;}}
}
class Launcher {
 [STAThread] static int Main(string[] argv) {
  string dir=AppDomain.CurrentDomain.BaseDirectory;
  string log=Path.Combine(dir,"launcher-"+DateTime.Now.ToString("yyyyMMdd-HHmmss-fff")+".log");
  Process p=null;
  string ws=Environment.GetEnvironmentVariable("CV_WORKSPACE_OVERRIDE");
  if(String.IsNullOrWhiteSpace(ws))ws=File.ReadAllText(Path.Combine(dir,"workspace-root.txt")).Trim();
  ws=Path.GetFullPath(ws);
  if(!Directory.Exists(Path.Combine(ws,"workspace-data"))) { MessageBox.Show("Workspace CROMAVEU indisponivel. Nenhum dado alterado."); return 2; }
  try {
   p=new Process();
   p.StartInfo=new ProcessStartInfo((Environment.GetEnvironmentVariable("CV_PYTHON") ?? "python.exe"),"-B \""+Path.Combine(dir,"entry_final.py")+"\"");
   if(Array.IndexOf(argv,"--health")>=0) p.StartInfo.Arguments+=" --health"; p.StartInfo.EnvironmentVariables["CV_WORKSPACE_ROOT"]=ws; p.StartInfo.EnvironmentVariables["OMP_NUM_THREADS"]="1"; p.StartInfo.EnvironmentVariables["OPENBLAS_NUM_THREADS"]="1"; p.StartInfo.EnvironmentVariables["MKL_NUM_THREADS"]="1"; p.StartInfo.WorkingDirectory=dir; p.StartInfo.CreateNoWindow=true; p.StartInfo.UseShellExecute=false; p.StartInfo.RedirectStandardOutput=true; p.StartInfo.RedirectStandardInput=true; p.StartInfo.RedirectStandardError=true;
   p.ErrorDataReceived+=(s,e)=>{if(e.Data!=null) File.AppendAllText(log,e.Data+Environment.NewLine);};
   p.Start(); p.BeginErrorReadLine();
   var line=p.StandardOutput.ReadLineAsync();
   if(!line.Wait(30000)) throw new Exception("Timeout backend");
   string url=line.Result;
   if(url==null || !url.StartsWith("http://127.0.0.1:")) throw new Exception("Backend unavailable");
   using(var w=new WebClient()) {
    string html=w.DownloadString(url+"/"); string tri=w.DownloadString(url+"/api/miner/status"); if(!html.Contains("CROMAV"))throw new Exception("Unexpected HTML");
    File.AppendAllText(log,"HTTP 200 / "+html.Length+" bytes; /api/miner/status "+tri.Length+" bytes; native PID "+p.Id+"; "+url+Environment.NewLine);
   }
   if(Array.IndexOf(argv,"--health")>=0) return 0;
   Application.EnableVisualStyles();
      var form=new RoundedWindow(); form.Text="CROMAVÉU Studio - Biblioteca R4"; form.Width=Array.IndexOf(argv,"--small")>=0?1024:1280; form.Height=Array.IndexOf(argv,"--small")>=0?720:850; form.Icon=Icon.ExtractAssociatedIcon(Application.ExecutablePath);
   form.Padding=new Padding(4);var web=new WebView2(); web.Dock=DockStyle.Fill; form.Controls.Add(web);form.Round();
   form.Shown+=async(s,e)=>{try{
     var env=await CoreWebView2Environment.CreateAsync(null,Path.Combine(ws,"webview-profile-final"));
     await web.EnsureCoreWebView2Async(env);
     web.CoreWebView2.NavigationStarting+=(o,a)=>{if(!a.Uri.StartsWith(url+"/") && a.Uri!=url) a.Cancel=true;};
     web.CoreWebView2.WebMessageReceived+=(o,a)=>{if(!a.Source.StartsWith(url+"/"))return;try{string cmd=a.TryGetWebMessageAsString();if(cmd=="cv-minimize")form.WindowState=FormWindowState.Minimized;else if(cmd=="cv-maximize")form.Toggle();else if(cmd=="cv-close")form.Close();else if(cmd=="cv-drag")form.DragFromContent();}catch(Exception ex){File.AppendAllText(log,ex.Message+Environment.NewLine);}};
     web.CoreWebView2.NavigationCompleted+=async(o,a)=>{if(!a.IsSuccess)return;try{await System.Threading.Tasks.Task.Delay(1500);string proof=await web.CoreWebView2.ExecuteScriptAsync(@"JSON.stringify({url:location.href,title:document.title,desk:document.querySelector('#workspace').dataset.desk,active:document.querySelector('#nav button.active')?.textContent,status:document.querySelector('.lib-note')?.textContent,counts:document.querySelectorAll('.lib-card').length,header:document.querySelectorAll('.topbar').length,windowControls:document.querySelectorAll('.cv-window-buttons').length,viewport:[innerWidth,innerHeight],controlsRight:(()=>{let a=document.querySelector('.cv-window-buttons').getBoundingClientRect(),b=document.querySelector('.topbar').getBoundingClientRect();return a.right<=b.right&&a.left>=b.left})(),oldMining:document.body.innerText.includes('VOTRA')})");File.WriteAllText(Path.Combine(dir,"native-r4-final-proof.json"),proof);File.AppendAllText(log,"Rounded top corner: "+(form.Region!=null&&!form.Region.IsVisible(0,0))+"; bottom straight: "+(form.Region!=null&&form.Region.IsVisible(1,form.ClientSize.Height-2)&&form.Region.IsVisible(form.ClientSize.Width-2,form.ClientSize.Height-2))+"; minimum="+form.MinimumSize.Width+"x"+form.MinimumSize.Height+Environment.NewLine);using(var stream=File.Create(Path.Combine(dir,"native-r4-final-preview.png"))){await web.CoreWebView2.CapturePreviewAsync(CoreWebView2CapturePreviewImageFormat.Png,stream);}}catch(Exception ex){File.AppendAllText(log,ex.ToString());}};
     web.Source=new Uri(url+"/?launch=1&library=1");
    } catch(Exception ex){File.AppendAllText(log,ex.ToString()); MessageBox.Show("Falha WebView2: "+ex.Message); form.Close();}
   };
   Application.Run(form); return 0;
  } catch(Exception ex){File.AppendAllText(log,ex.ToString());return 1;}
  finally{if(p!=null){try{p.StandardInput.WriteLine();if(!p.WaitForExit(10000))p.Kill();}catch{} p.Dispose();}}
 }
}


