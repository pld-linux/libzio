Summary:	Wrapper library for reading or writing gzip/bzip2/lzma/xz files
Summary(pl.UTF-8):	Biblioteka pośrednia do odczytu i zapisu plików gzip/bzip2/lzma/xz
Name:		libzio
Version:	1.12
Release:	1
License:	GPL v2+
Group:		Libraries
Source0:	https://downloads.sourceforge.net/libzio/%{name}-%{version}.tar.bz2
# Source0-md5:	fb97c54ecf7305d49c85b54ffba7bdca
URL:		https://libzio.sourceforge.net/
BuildRequires:	bzip2-devel
BuildRequires:	gcc >= 6:14.1
BuildRequires:	xz-devel
BuildRequires:	zlib-devel
BuildRequires:	zstd-devel
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
This small library provides with the help of the fopencookie(3) of the
glibc and the libz, libbz2 and libzma a simple interface for reading
or writing gzip/bzip2/lzma/xz files.

%description -l pl.UTF-8
Ta mała biblioteka przy pomocy funkcji fopencookie(3) z glibc i
bibliotek libz/libbz2/liblzma dostarcza prosty interfejs do odczytu i
zapisu plików gzip/bzip2/lzma/xz.

%package devel
Summary:	Header files for libzio library
Summary(pl.UTF-8):	Pliki nagłówkowe biblioteki libzio
Group:		Development/Libraries
Requires:	%{name}%{?_isa} = %{version}-%{release}

%description devel
Header files for libzio library.

%description devel -l pl.UTF-8
Pliki nagłówkowe biblioteki libzio.

%package static
Summary:	Static libzio library
Summary(pl.UTF-8):	Statyczna biblioteka libzio
Group:		Development/Libraries
Requires:	%{name}-devel%{?_isa} = %{version}-%{release}

%description static
Static libzio library.

%description static -l pl.UTF-8
Statyczna biblioteka libzio.

%prep
%setup -q

%build
# ensure C23 for bool support without <stdbool.h>
%{__make} \
	CC="%{__cc}" \
	RPM_OPT_FLAGS="%{rpmcflags} -std=c23"

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT \
	libdir=%{_libdir}

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc README
%{_libdir}/libzio.so.*.*
%ghost %{_libdir}/libzio.so.1

%files devel
%defattr(644,root,root,755)
%{_libdir}/libzio.so
%{_includedir}/zio.h
%{_mandir}/man3/fzopen.3*

%files static
%defattr(644,root,root,755)
%{_libdir}/libzio.a
