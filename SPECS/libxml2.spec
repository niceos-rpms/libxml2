%bcond_with  32bit

Name:           libxml2
Version:        2.14.5
Release:        1%{?dist}
Summary:        Library for parsing and processing XML documents
Summary(ru):    Библиотека для разбора и обработки XML-документов
License:        MIT
URL:            http://xmlsoft.org
Source0:        https://download.gnome.org/sources/libxml2/2.14/%{name}-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  ncurses-devel
BuildRequires:  pkg-config
BuildRequires:  python3-devel
BuildRequires:  python3-xml
BuildRequires:  readline-devel
BuildRequires:  zlib-devel

Requires:       ncurses-libs
Requires:       readline
Requires:       zlib

Provides:       pkgconfig(libxml-2.0)

%description
libxml2 is a C library for parsing and processing XML. It provides a rich set of
features (including XPath, XPointer, and XInclude) and is widely used for
reliable and high-performance XML handling.

%description -l ru
libxml2 — это библиотека на C для разбора и обработки XML-документов. Она
поддерживает основные стандарты XML, включая XPath, XPointer и XInclude, и
обеспечивает высокую производительность и надежность при работе с XML-файлами.

%package -n     python3-libxml2
Summary:        Python 3 bindings for the libxml2 XML parsing library
Summary(ru):    Привязки Python 3 к библиотеке libxml2 для разбора XML
Requires:       %{name} = %{version}-%{release}
Requires:       python3

%description -n python3-libxml2
Python 3 modules that provide bindings to libxml2 for parsing and processing
XML documents.

%description -l ru -n python3-libxml2
Подпакет python3-libxml2 содержит модули Python 3 для работы с библиотекой
libxml2, которая предоставляет функционал для разбора и обработки XML-документов.

%package        devel
Summary:        Development files for the libxml2 library
Summary(ru):    Файлы разработки для библиотеки libxml2
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-devel
Header files, pkg-config metadata, and linker symlinks for developing
applications that use libxml2.

%description -l ru -n %{name}-devel
Файлы для разработки приложений, использующих библиотеку libxml2: заголовочные
файлы, метаданные pkg-config и симлинки для линковки.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -p1

%build
mkdir -p build64
pushd build64
%configure64 \
    --disable-static        \
    --with-history          \
    --with-icu              \
    PYTHON=/usr/bin/python3 \
    --docdir=/usr/share/doc/libxml2-%{version}
%make_build
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
CC="gcc -m32" CXX="g++ -m32"         \
PKG_CONFIG_PATH=/usr/lib32/pkgconfig \
../configure --prefix=/usr            \
            --libdir=/usr/lib32      \
            --host=i686-pc-linux-gnu \
            --sysconfdir=/etc        \
            --disable-static         \
            --with-history           \
            --with-icu               \
            --without-python
%make_build
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif

rm -vf %{buildroot}/usr/lib/libxml2.la &&
sed '/libs=/s/xml2.*/xml2"/' -i %{buildroot}/usr/bin/xml2-config

%post   -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%defattr(-,root,root)
%attr(0755,root,root) %{_libdir}/%{name}.so.*
%{_bindir}/*

%files -n python3-libxml2
%defattr(-,root,root)
%{python3_sitelib}/*

%files devel
%defattr(-,root,root)
%{_libdir}/%{name}.so
%{_includedir}/*
%{_libdir}/pkgconfig/libxml-2.0.pc
%{_libdir}/cmake/libxml2/libxml2-config.cmake
%{_docdir}/*
%{_datadir}/gtk-doc/*
%{_mandir}/man1/*
# %{_datadir}/aclocal/*

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Wed Jan 07 2026 NiceOS Team <niceos@ncsgp.ru> - 2.14.5-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
