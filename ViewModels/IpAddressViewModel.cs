using IPView.Models;
using Newtonsoft.Json;
using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Linq;
using System.Net.Http;
using System.Text;
using System.Threading.Tasks;
using System.Windows;

namespace IPView.ViewModels
{
    internal class IpAddressViewModel : INotifyPropertyChanged
    {
        private IpModel _ipView;

        public event PropertyChangedEventHandler PropertyChanged;

        public IpAddressViewModel()
        {
            _ipView = new IpModel();
            FetchPublicIP();
        }

        public string PublicIP
        {
            get { return _ipView.PublicIP; }
            set
            {
                _ipView.PublicIP = value;
                OnPropertyChanged(nameof(PublicIP));
            }
        }


        private async void FetchPublicIP()
        {
            using (HttpClient client = new HttpClient())
            {
                try
                {
                    string response = await client.GetStringAsync("https://api64.ipify.org?format=json");
                    dynamic result = JsonConvert.DeserializeObject(response);
                    PublicIP = result.ip;
                }
                catch (Exception ex)
                {
                    // Handle exception, e.g., log or display an error message.
                    MessageBox.Show(ex.Message);
                }
            }
        }

        protected virtual void OnPropertyChanged(string propertyName)
        {
            PropertyChanged?.Invoke(this, new PropertyChangedEventArgs(propertyName));
        }
    }
}
