Name:           oplus-connect
Version:        1.1.0.1
Release:        1%{?dist}
Summary:        An unofficial Linux client for O+ Connect

License:        MIT
URL:            https://github.com/CAB233/oplus-connect
Source:         %{url}/archive/v%{version}/v%{version}.tar.gz

Requires:       iproute
Requires:       libwayland-client
Requires:       vulkan-loader
Requires:       xdg-desktop-portal

BuildRequires:  cargo-rpm-macros
BuildRequires:  gcc
BuildRequires:  cmake
BuildRequires:  libxkbcommon-devel
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(libavcodec)
BuildRequires:  pkgconfig(libavutil)
BuildRequires:  pkgconfig(libswscale)
BuildRequires:  pkgconfig(libpipewire-0.3)
BuildRequires:  pkgconfig(libspa-0.2)
BuildRequires:  pkgconfig(opus)

Recommends:     libva
Suggests:       NetworkManager

%description
An unofficial Linux client for O+ Connect.

%prep
%autosetup -c -T -n %{name}-%{version}/oplus-connect-gui
tar --strip-components=1 -C .. -xf %{S:0}
%cargo_prep -N
%{__cargo} fetch --locked --config net.offline=false

%build
%cargo_build -- --frozen
%cargo_vendor_manifest
# Fix 'Dependency tokens must begin with alpha-numeric, '_' or '/': *** FATAL ERROR ***'
sed -i '/^oplus-connect-daemon /d' cargo-vendor.txt
%{cargo_license_summary}
%{cargo_license} > LICENSE.dependencies

%install
install -Dvm755 target/rpm/oplus-connect-gui %{buildroot}%{_bindir}/oplus-connect
install -Dvm644 ../oplus-connect.desktop %{buildroot}%{_datadir}/applications/oplus-connect.desktop
install -Dvm644 ../oplus-connect-gui/assets/app-icon.png %{buildroot}%{_datadir}/icons/hicolor/512x512/apps/oplus-connect.png
install -Dvm644 ../oplus-connect-gui/assets/*.png -t %{buildroot}%{_datadir}/oplus-connect/assets/

%files
%license ../LICENSE
%license LICENSE.dependencies
%license cargo-vendor.txt
%doc ../README.md
%{_bindir}/oplus-connect
%{_datadir}/applications/oplus-connect.desktop
%{_datadir}/icons/hicolor/512x512/apps/oplus-connect.png
%{_datadir}/oplus-connect/assets/*.png
