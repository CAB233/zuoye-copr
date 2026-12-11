Name:           oplus-connect
Version:        0^git20261210.ca92841
Release:        1%{?dist}
Summary:        An unofficial Linux client for O+ Connect

%global         short_commit %(bash -c "echo '%{version}' | sed 's/.*\\.//'")

License:        MIT
URL:            https://github.com/YuKongA/oplus-connect
Source:         %{url}/archive/%{short_commit}/oplus-connect-%{short_commit}.tar.gz

Requires:       gstreamer1-plugins-bad-free
Requires:       gstreamer1-plugins-base
Requires:       gstreamer1-plugins-good
Requires:       iproute
Requires:       libnice-gstreamer1
Requires:       pipewire-gstreamer
Requires:       vulkan-loader
Requires:       xdg-desktop-portal


BuildRequires:  cargo-rpm-macros
BuildRequires:  gcc
BuildRequires:  libxkbcommon-devel
BuildRequires:  libxkbcommon-x11-devel
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gstreamer-1.0)
BuildRequires:  pkgconfig(gstreamer-plugins-base-1.0)
BuildRequires:  pkgconfig(gstreamer-webrtc-1.0)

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
