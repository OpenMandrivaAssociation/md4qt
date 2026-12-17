%define major 5.5
%define libname %mklibname md4qt %{major}
%define devname %mklibname md4qt -d

Name:		md4qt
Version:	5.5.0
Release:	1
Summary:	C++ library for parsing Markdown
License:	MIT
Group:		System/Libraries
URL:		https://invent.kde.org/libraries/md4qt
Source0:	https://download.kde.org/stable/md4qt/%{version}/%{name}-%{version}.tar.xz

BuildRequires:	cmake
BuildRequires:	ninja
BuildRequires:	cmake(ECM)
BuildRequires:	cmake(Qt6Core)
BuildSystem:	cmake
# The default build is static and runs tests. Tests pull bundled doctest
# and cmark-gfm; the shared library is what marknote links.
BuildOption:	-DBUILD_MD4QT_TESTS:BOOL=OFF

%description
md4qt parses CommonMark and GitHub-flavored Markdown into a document tree.
Marknote uses it to edit notes.

%package -n %{libname}
Summary:	Markdown parser library
Group:		System/Libraries

%description -n %{libname}
Shared library for md4qt.

%files -n %{libname}
%doc README.md
%license LICENSES/MIT.txt
%{_libdir}/libmd4qt.so.%{major}*

%package -n %{devname}
Summary:	Development files for md4qt
Group:		Development/KDE and Qt
Requires:	%{libname} = %{EVRD}
Requires:	cmake(Qt6Core)
Provides:	%{name}-devel = %{EVRD}

%description -n %{devname}
Headers and CMake files for md4qt.

%files -n %{devname}
%{_includedir}/md4qt/
%{_libdir}/libmd4qt.so
%{_libdir}/cmake/md4qt/
