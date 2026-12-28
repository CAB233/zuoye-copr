Name:           shh
Version:        2026.12.27
Release:        1%{?dist}
Summary:        Systemd Hardening Helper

License:        GPL-3.0-only
URL:            https://github.com/desbma/shh
Source0:        %{url}/archive/refs/tags/v%{version}/%{name}-%{version}.tar.gz

BuildRequires:  cargo-rpm-macros
BuildRequires:  gcc-c++
BuildRequires:  strace
BuildRequires:  systemd

Requires:       strace
Requires:       systemd

%description
Automatic systemd service hardening guided by strace profiling.

%prep
%autosetup
%cargo_prep -N
%{__cargo} fetch --locked --config net.offline=false

%build
%cargo_build -- --frozen
%cargo_vendor_manifest
%{cargo_license_summary}
%{cargo_license} > LICENSE.dependencies

install -dvm755 target/shellcompletions
%{__cargo} run \
    --frozen \
    --features generate-extras \
    -- gen-shell-completions \
    target/shellcompletions/

%install
install -Dvm755 target/rpm/shh %{buildroot}%{_bindir}/shh

install -Dvm644 target/shellcompletions/shh.bash \
    %{buildroot}%{bash_completions_dir}/shh
install -Dvm644 target/shellcompletions/_shh \
    %{buildroot}%{zsh_completions_dir}/_shh
install -Dvm644 target/shellcompletions/shh.fish \
    %{buildroot}%{fish_completions_dir}/shh.fish

%files
%license LICENSE
%license LICENSE.dependencies
%license cargo-vendor.txt
%doc README.md
%{_bindir}/shh
%{bash_completions_dir}/shh
%{zsh_completions_dir}/_shh
%{fish_completions_dir}/shh.fish
