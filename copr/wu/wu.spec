# we're using prebuilt binaries.
%global debug_package %{nil}

Name:           wu
Version:        1.8.1
Release:        1%{?dist}
Summary:        Code editor and agent workspace

License:        MIT
URL:            https://github.com/dstrml/wu
Source0:        %{url}/releases/download/v%{version}/wu-linux-x86_64.tar.gz
Source1:        %{url}/releases/download/v%{version}/wu-linux-aarch64.tar.gz

%description
Wu is a fast, native code editor written in Rust, with a clean,
modern design and coding agents built in. The name comes from 
wu wei: effortless action. Wu is a fork of Zed but diverges 
heavily from it.

%prep
%autosetup -c -T
%ifarch x86_64
tar xf %{S:0}
%endif
%ifarch aarch64
tar xf %{S:1}
%endif

%build
# we're using prebuilt binaries.

%install
install -Dvm755 wu.app/bin/wu -t %{buildroot}%{_bindir}/
install -Dvm755 wu.app/libexec/wu-editor -t %{buildroot}%{_libexecdir}/
mkdir -pv %{buildroot}%{_datadir}/
cp -rv wu.app/share/* %{buildroot}%{_datadir}/

%files
%license wu.app/licenses.md
%{_bindir}/wu
%{_libexecdir}/wu-editor
%{_datadir}/applications/me.farshed.Wu.desktop
%{_datadir}/icons/hicolor/
