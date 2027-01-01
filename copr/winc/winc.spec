# Workaround for COPR compile timeout.
%global rustflags_debuginfo 1
%global rustflags_codegen_units 16
%global build_rustflags %build_rustflags -Clink-arg=-fuse-ld=lld

Name:           winc
Version:        0.4.408
Release:        1%{?dist}
Summary:        A lighter, faster desktop code editor

License:        GPL-3.0-or-later
URL:            https://github.com/DEEIX-AI/Winc
Source0:        %{url}/archive/v%{version}/Winc-%{version}.tar.gz

BuildRequires:  cargo-rpm-macros >= 26
BuildRequires:  curl
BuildRequires:  desktop-file-utils
BuildRequires:  gcc
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xcursor)
BuildRequires:  pkgconfig(xi)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(xrandr)

# Window system libraries are loaded at runtime via dlopen().
Requires:       fontconfig
Requires:       hicolor-icon-theme
Requires:       libX11.so.6()(64bit)
Requires:       libX11-xcb.so.1()(64bit)
Requires:       libxcb.so.1()(64bit)
Requires:       libXcursor.so.1()(64bit)
Requires:       libXi.so.6()(64bit)
Requires:       libXrandr.so.2()(64bit)
Requires:       libxkbcommon.so.0()(64bit)
Requires:       libxkbcommon-x11.so.0()(64bit)
Requires:       libwayland-client.so.0()(64bit)
Recommends:     dejavu-sans-fonts
Recommends:     poppler-utils

%description
A native Rust code editor with its own rendering engine, Git integration,
and built-in terminal.

%prep
%autosetup -n Winc-%{version}
%cargo_prep -N
%{__cargo} fetch --locked --config net.offline=false

%build
# Workaround for COPR compile timeout.
export CARGO_PROFILE_RPM_LTO=thin

# Keep on-demand download for remote SSH winc-server binaries, while disabling
# Winc's own in-app update checker by omitting WINC_UPDATE_PUBLIC_KEY.
export WINC_UPDATE_CHANNELS="stable=https://winc.si/releases"
unset WINC_UPDATE_PUBLIC_KEY

servers_dir="$(mktemp -d)"
trap 'rm -rf -- "${servers_dir}"' EXIT
manifest=()
for sys in Linux-x86_64 Linux-aarch64 Darwin-arm64 Darwin-x86_64 Windows-x86_64 Windows-aarch64; do
    file="${servers_dir}/winc-server-${sys}"
    curl -fsSL -o "${file}" "%{url}/releases/download/v%{version}/winc-server-%{version}-${sys}"
    size="$(stat -c '%s' "${file}")"
    sha="$(sha256sum "${file}" | awk '{print $1}')"
    manifest+=("${sys}:${size}:${sha}")
done
rm -rf -- "${servers_dir}"
trap - EXIT
export WINC_REMOTE_SERVERS="${manifest[*]}"

%cargo_build -- --frozen -p winc -p winc-pty
%cargo_vendor_manifest
%{cargo_license_summary}
%{cargo_license} > LICENSE.dependencies

%install
install -Dvm755 target/rpm/winc target/rpm/winc-pty -t %{buildroot}%{_bindir}
install -Dvm644 crates/winc-app/assets/icon.svg \
    %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/winc.svg
install -Dvm644 crates/winc-app/assets/file-icons/project.svg \
    %{buildroot}%{_datadir}/icons/hicolor/scalable/mimetypes/application-x-winc-project.svg
install -Dvm644 release/linux/winc.xml \
    %{buildroot}%{_datadir}/mime/packages/winc.xml
install -Dvm644 \
    release/linux/file-manager/winc-open-file.desktop \
    release/linux/file-manager/winc-open-folder.desktop \
    -t %{buildroot}%{_datadir}/kio/servicemenus
install -Dvm644 release/linux/file-manager/winc-open-*.nemo_action \
    -t %{buildroot}%{_datadir}/nemo/actions
desktop-file-install --dir=%{buildroot}%{_datadir}/applications \
    release/linux/winc.desktop
desktop-file-install --dir=%{buildroot}%{_datadir}/applications \
    release/linux/winc-url-handler.desktop

%files
%license LICENSE
%license NOTICE
%license LICENSE.dependencies
%license cargo-vendor.txt
%doc README.md
%{_bindir}/winc
%{_bindir}/winc-pty
%{_datadir}/applications/winc.desktop
%{_datadir}/applications/winc-url-handler.desktop
%{_datadir}/icons/hicolor/scalable/apps/winc.svg
%{_datadir}/icons/hicolor/scalable/mimetypes/application-x-winc-project.svg
%{_datadir}/mime/packages/winc.xml
%dir %{_datadir}/kio
%dir %{_datadir}/kio/servicemenus
%{_datadir}/kio/servicemenus/winc-open-file.desktop
%{_datadir}/kio/servicemenus/winc-open-folder.desktop
%dir %{_datadir}/nemo
%dir %{_datadir}/nemo/actions
%{_datadir}/nemo/actions/winc-open-*.nemo_action
