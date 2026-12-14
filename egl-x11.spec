Name:           egl-x11
Version:        1.0.7
Release:        2%{?dist}
Summary:        NVIDIA XLib and XCB EGL Platform Library
License:        Apache-2.0
URL:            https://github.com/NVIDIA/egl-x11

Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz

# Allow building with an older meson:
Patch0:         egl-x11-meson-0.58.patch
# Present 1.4 definitions missing from libxcb < 1.16:
Patch1:         egl-x11-present-async-may-tear.patch

BuildRequires:  gcc
BuildRequires:  meson
BuildRequires:  pkgconfig(eglexternalplatform) >= 1.2
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(gbm) >= 21.2.0
BuildRequires:  pkgconfig(libdrm) >= 2.4.99
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(x11-xcb)
# Minimum version 1.17.0 for explicit sync support (Fedora 40+):
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xcb-dri3)
BuildRequires:  pkgconfig(xcb-present)

# Required for directory ownership
Requires:       libglvnd-egl%{?_isa}

%description
This is an EGL platform library for the NVIDIA driver to support XWayland via
xlib (using EGL_KHR_platform_x11) or xcb (using EGL_EXT_platform_xcb).

%prep
%autosetup -p1

%build
%meson \
  -D xcb=true \
  -D xlib=enabled
%meson_build

%install
%meson_install

rm -fv %{buildroot}%{_libdir}/*.so

%files
%license LICENSE
%doc README.md
%{_libdir}/libnvidia-egl-xcb.so.1
%{_libdir}/libnvidia-egl-xcb.so.%{version}
%{_libdir}/libnvidia-egl-xlib.so.1
%{_libdir}/libnvidia-egl-xlib.so.%{version}
%{_datadir}/egl/egl_external_platform.d/20_nvidia_xcb.json
%{_datadir}/egl/egl_external_platform.d/20_nvidia_xlib.json

%changelog
* Mon Dec 14 2026 Simone Caronni <negativo17@gmail.com> - 1.0.7-2
- Fix build with libxcb < 1.16.

* Mon Dec 14 2026 Simone Caronni <negativo17@gmail.com> - 1.0.7-1
- Update to 1.0.7.

* Fri Sep 04 2026 Simone Caronni <negativo17@gmail.com> - 1.0.6-1
- Update to 1.0.6.

* Sat Mar 07 2026 Simone Caronni <negativo17@gmail.com> - 1.0.5-1
- Update to version 1.0.5.

* Wed Dec 10 2025 Simone Caronni <negativo17@gmail.com> - 1.0.4-1
- Update to 1.0.4.

* Thu Aug 14 2025 Simone Caronni <negativo17@gmail.com> - 1.0.3-1
- Update to 1.0.3.

* Mon Jun 02 2025 Simone Caronni <negativo17@gmail.com> - 1.0.2-1
- Update to 1.0.2.

* Tue Apr 22 2025 Simone Caronni <negativo17@gmail.com> - 1.0.1-6
- Update to final 1.0.1.

* Thu Mar 27 2025 Simone Caronni <negativo17@gmail.com> - 1.0.1~20250324git0558d54-5
- Update to latest snapshot.

* Mon Mar 24 2025 Simone Caronni <negativo17@gmail.com> - 1.0.1~20250320git4c691fa-4
- Update to latest snapshot.

* Mon Mar 17 2025 Simone Caronni <negativo17@gmail.com> - 1.0.1~20250311gitb403f3a-3
- Update to latest snapshot.

* Thu Jan 16 2025 Fedora Release Engineering <releng@fedoraproject.org> - 1.0.1~20241213git61e70b0-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_42_Mass_Rebuild

* Mon Dec 16 2024 Simone Caronni <negativo17@gmail.com> - 1.0.1~20241213git61e70b0-1
- Update to 1.0.1 pre-release snapshot.

* Thu Dec 12 2024 Simone Caronni <negativo17@gmail.com> - 1.0.0-4
- Update to final 1.0.0 (no change).
