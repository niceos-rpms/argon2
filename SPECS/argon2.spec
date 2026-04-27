%global libname  libargon2
%global soname   1

Name:           argon2
Version:        20190702
Release:        1%{?dist}
Summary:        Library for working with the Argon2 hashing algorithm
Summary(ru):    Библиотека для работы с алгоритмом хеширования Argon2
License:        Apache-2.0
URL:            https://github.com/P-H-C/phc-winner-argon2
Source0:        https://github.com/P-H-C/phc-winner-argon2/archive/refs/tags/%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  make

Requires:       %{libname} = %{version}-%{release}
Requires:       libpwquality

%description
Argon2 is a password hashing algorithm and the winner of the Password Hashing
Competition (PHC) in 2015. It is designed to resist GPU and specialized
hardware attacks. This package provides the Argon2 command-line utility.

%description -l ru
Argon2 — алгоритм хеширования паролей, победивший в конкурсе Password Hashing
Competition (PHC) в 2015 году. Он предназначен для защиты паролей от атак с
использованием GPU и другого специализированного оборудования. Этот пакет
содержит утилиту командной строки Argon2.

%package        -n %{libname}
Summary:        Library for working with the Argon2 password hashing algorithm
Summary(ru):    Библиотека для работы с алгоритмом хеширования паролей Argon2
Provides:       %{libname}.so.%{soname}()(64bit)

%description -n %{libname}
This subpackage provides the shared Argon2 library.

%description -l ru -n %{libname}
Подпакет содержит разделяемую библиотеку Argon2.

%package        -n %{libname}-devel
Summary:        Development files for the argon2 library
Summary(ru):    Файлы разработки для библиотеки argon2
Requires:       %{libname} = %{version}-%{release}

%description -n %{libname}-devel
This subpackage contains headers, pkg-config metadata and development symlinks
needed to build applications against libargon2.

%description -l ru -n %{libname}-devel
Подпакет содержит заголовочные файлы, данные pkg-config и линковочные симлинки,
необходимые для сборки приложений, использующих libargon2.

%prep
%autosetup -p1 -n phc-winner-%{name}-%{version}

%build
%make_build LIBRARY_REL=lib OPTTARGET=%{_arch}

%install
%make_install LIBRARY_REL=lib OPTTARGET=%{_arch} \
    PREFIX=%{_prefix} %{?_smp_mflags}

rm -f %{buildroot}%{_libdir}/*.a
install -Dpm 644 %{libname}.pc %{buildroot}%{_libdir}/pkgconfig/%{libname}.pc

%if 0%{?with_check}
%check
make test %{?_smp_mflags}
%endif

%clean
rm -rf %{buildroot}/*

%post   -n %{libname} -p /sbin/ldconfig
%postun -n %{libname} -p /sbin/ldconfig

%files
%defattr(-,root,root,-)
%{_bindir}/%{name}

%files -n %{libname}
%defattr(-,root,root,-)
%attr(755,root,root) %{_libdir}/%{libname}.so.%{soname}

%files -n %{libname}-devel
%defattr(-,root,root,-)
%{_includedir}/%{name}.h
%{_libdir}/%{libname}.so
%{_libdir}/pkgconfig/%{libname}.pc

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 20190702-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
