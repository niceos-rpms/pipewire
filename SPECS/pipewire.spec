%global majorversion 1
%global minorversion 5
%global microversion 85

%global apiversion   0.3
%global spaversion   0.2
%global soversion    0
%global libversion   %{soversion}.%(bash -c '((intversion = (%{minorversion} * 100) + %{microversion})); echo ${intversion}').0
%global ms_version   0.4.2

# RU: Усеченные опции: без привязки к чужим дистрибутивам.
# EN: Trimmed options: not tied to other distributions.
%bcond_without alsa
%bcond_without vulkan
%bcond_without v4l2
%bcond_without jack

# RU: По умолчанию отключаем спорные/тяжелые фичи (можно включать при необходимости).
# EN: Disable questionable/heavy features by default (can be enabled if needed).
%bcond_with pulse
%bcond_with jackserver_plugin
%bcond_with libmysofa
%bcond_with lv2
%bcond_with roc
%bcond_with ffado
%bcond_with onnx
%bcond_with libcamera_plugin

Name:           pipewire
Version:        %{majorversion}.%{minorversion}.%{microversion}
Release:        1%{?dist}
Summary:        Media sharing server
Summary(ru):    Мультимедийный сервер PipeWire

License:        MIT
URL:            https://pipewire.org/
Source0:        https://gitlab.freedesktop.org/pipewire/pipewire/-/archive/%{version}/pipewire-%{version}.tar.gz
Source1:        pipewire.sysusers

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  gettext
BuildRequires:  meson >= 0.59.0
BuildRequires:  pkgconfig
BuildRequires:  systemd
BuildRequires:  systemd-devel
BuildRequires:  systemd-rpm-macros

BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(gio-unix-2.0) >= 2.32
BuildRequires:  pkgconfig(glib-2.0) >= 2.32
BuildRequires:  pkgconfig(libudev)

BuildRequires:  pkgconfig(gstreamer-1.0) >= 1.10.0
BuildRequires:  pkgconfig(gstreamer-allocators-1.0) >= 1.10.0
BuildRequires:  pkgconfig(gstreamer-base-1.0) >= 1.10.0
BuildRequires:  pkgconfig(gstreamer-net-1.0) >= 1.10.0
BuildRequires:  pkgconfig(gstreamer-plugins-base-1.0) >= 1.10.0

BuildRequires:  avahi-devel
BuildRequires:  fftw-devel
BuildRequires:  fdk-aac
BuildRequires:  libcanberra-devel
BuildRequires:  libebur128-devel
BuildRequires:  liblc3-devel
BuildRequires:  libsndfile-devel
BuildRequires:  libusb1-devel
BuildRequires:  libuv-devel
BuildRequires:  ncurses-devel
BuildRequires:  openssl-devel
BuildRequires:  pulseaudio-libs-devel
BuildRequires:  readline-devel
BuildRequires:  sbc-devel
BuildRequires:  spandsp-devel
BuildRequires:  speexdsp-devel

BuildRequires:  pkgconfig(bluez)

BuildRequires:  alsa-lib-devel
BuildRequires:  libv4l-devel

# RU: Документация.
# EN: Documentation.
BuildRequires:  doxygen
BuildRequires:  graphviz
BuildRequires:  python3-docutils

Requires:       %{name}-libs%{?_isa} = %{version}-%{release}
Requires:       pipewire-session-manager
Requires:       rtkit
Requires:       systemd

# Для суффикса символов библиотеки (rich deps на 64-bit)

%if 0%{?__isa_bits} == 32
%global libsymbolsuffix %{nil}
%else
%global libsymbolsuffix ()(%{__isa_bits}bit)
%endif

# Для rich-зависимости на libdecor

%global libdecor_majver 0

# Гарантируем подтягивание libdecor при наличии libwayland-client

Requires:       (libdecor-%{libdecor_majver}.so.%{libdecor_majver}%{libsymbolsuffix} if libwayland-client)

# Давно форкнутый hidraw, кастомизированный для SDL

Provides:       bundled(hidraw)

%description
PipeWire is a multimedia server for Linux and other Unix like operating
systems.

%description -l ru
PipeWire — мультимедийный сервер для Linux и других Unix-подобных систем.

%package        libs
Summary:        Libraries for PipeWire clients
Summary(ru):    Библиотеки для клиентов PipeWire
License:        MIT AND GPL-2.0-or-later AND BSD-2-Clause AND LGPL-2.0-or-later
Obsoletes:      %{name}-libpulse < %{version}-%{release}

%description -n %{name}-libs
This package contains the runtime libraries for any application that wishes
to interface with a PipeWire media server.

%description -l ru -n %{name}-libs
Пакет содержит runtime-библиотеки для приложений, которые взаимодействуют с
мультимедийным сервером PipeWire.

%package        gstreamer
Summary:        GStreamer elements for PipeWire
Summary(ru):    Элементы GStreamer для PipeWire
License:        MIT
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description -n %{name}-gstreamer
This package contains GStreamer elements to interface with a PipeWire media server.

%description -l ru -n %{name}-gstreamer
Пакет содержит элементы GStreamer для взаимодействия с PipeWire.

%package        devel
Summary:        Headers and libraries for PipeWire client development
Summary(ru):    Файлы разработки для клиентов PipeWire
License:        MIT
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
Headers and libraries for developing applications that can communicate with
a PipeWire media server.

%description -l ru -n %{name}-devel
Заголовки и библиотеки для разработки приложений, взаимодействующих с PipeWire.

%package        doc
Summary:        PipeWire documentation
Summary(ru):    Документация PipeWire
License:        MIT

%description -n %{name}-doc
This package contains documentation for the PipeWire media server.

%description -l ru -n %{name}-doc
Документация для мультимедийного сервера PipeWire.

%package        utils
Summary:        PipeWire utilities
Summary(ru):    Утилиты PipeWire
License:        MIT
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description -n %{name}-utils
This package contains command line utilities for the PipeWire media server.

%description -l ru -n %{name}-utils
Пакет содержит консольные утилиты для PipeWire.

%if %{with alsa}
%package        alsa
Summary:        PipeWire ALSA support
Summary(ru):    Поддержка ALSA для PipeWire
License:        MIT
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description -n %{name}-alsa
This package contains an ALSA plugin for the PipeWire media server.

%description -l ru -n %{name}-alsa
Пакет содержит ALSA-плагин для PipeWire.
%endif

%if %{with libcamera_plugin}
%package        plugin-libcamera
Summary:        PipeWire libcamera support
Summary(ru):    Поддержка libcamera для PipeWire
License:        MIT
BuildRequires:  libcamera-devel
BuildRequires:  libdrm-devel
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}
Requires:       libcamera
Requires:       libdrm

%description -n %{name}-plugin-libcamera
This package contains the PipeWire spa plugin to access cameras through libcamera.

%description -l ru -n %{name}-plugin-libcamera
Пакет содержит spa-плагин PipeWire для доступа к камерам через libcamera.
%endif

%if %{with vulkan}
%package        plugin-vulkan
Summary:        PipeWire vulkan support
Summary(ru):    Поддержка Vulkan для PipeWire
License:        MIT
BuildRequires:  pkgconfig(vulkan)
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description -n %{name}-plugin-vulkan
This package contains the PipeWire spa plugin for vulkan.

%description -l ru -n %{name}-plugin-vulkan
Пакет содержит spa-плагин PipeWire для Vulkan.
%endif

%if %{with jack}
%package jack-audio-connection-kit-libs
Summary:        PipeWire JACK implementation libraries
License:        MIT
Recommends:     %{name}%{?_isa} = %{version}-%{release}
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}
Requires:       %{name}-jack-audio-connection-kit%{?_isa} = %{version}-%{release}
# Replaces libjack subpackage
Obsoletes:      %{name}-libjack < 0.3.19-2
Provides:       %{name}-libjack = %{version}-%{release}
Provides:       %{name}-libjack%{?_isa} = %{version}-%{release}
 
%description jack-audio-connection-kit-libs
This package provides a JACK implementation libraries based on PipeWire
 
%package jack-audio-connection-kit
Summary:        PipeWire JACK implementation
License:        MIT
Recommends:     %{name}%{?_isa} = %{version}-%{release}
Requires:       %{name}-jack-audio-connection-kit-libs%{?_isa} = %{version}-%{release}
# Replaces libjack subpackage
%if ! (0%{?fedora} && 0%{?fedora} < 34)
# Ensure this is provided by default to route all audio
Supplements:    %{name} = %{version}-%{release}
# Replace JACK with PipeWire-JACK
## N.B.: If jack gets updated in F33, this will need to be bumped
Obsoletes:      jack-audio-connection-kit < 1.9.16-2
# Fix upgrade path to f38, see #2203789
Obsoletes:      jack-audio-connection-kit-example-clients < 1.9.22
%endif
 
%description jack-audio-connection-kit
This package provides a JACK implementation based on PipeWire
 
%package jack-audio-connection-kit-devel
Summary:        Development files for %{name}-jack-audio-connection-kit
License:        MIT
Requires:       %{name}-jack-audio-connection-kit-libs%{?_isa} = %{version}-%{release}
Enhances:       %{name}-jack-audio-connection-kit-libs
 
%description jack-audio-connection-kit-devel
This package provides development files for building JACK applications
using PipeWire's JACK library.
%endif
 
%if %{with jackserver_plugin}
%package plugin-jack
Summary:        PipeWire media server JACK support
License:        MIT
BuildRequires:  jack-audio-connection-kit-devel
Recommends:     %{name}%{?_isa} = %{version}-%{release}
Requires:       %{name}-jack-audio-connection-kit-libs = %{version}-%{release}
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}
Requires:       jack-audio-connection-kit
 
%description plugin-jack
This package contains the PipeWire spa plugin to connect to a JACK server.
%endif

%if %{with v4l2}
%package        v4l2
Summary:        PipeWire v4l2 LD_PRELOAD support
Summary(ru):    Перехват v4l2 через LD_PRELOAD для PipeWire
License:        MIT
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description -n %{name}-v4l2
This package contains an LD_PRELOAD library that redirects v4l2 applications to PipeWire.

%description -l ru -n %{name}-v4l2
Пакет содержит библиотеку LD_PRELOAD, перенаправляющую v4l2-приложения в PipeWire.
%endif

%package        module-x11
Summary:        PipeWire X11 support
Summary(ru):    Поддержка X11 для PipeWire
License:        MIT
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description -n %{name}-module-x11
This package contains X11 bell support for PipeWire.

%description -l ru -n %{name}-module-x11
Пакет содержит поддержку X11 bell для PipeWire.

%package        config-rates
Summary:        PipeWire multirate configuration
Summary(ru):    Конфигурация multirate для PipeWire
License:        MIT
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description -n %{name}-config-rates
This package contains the configuration files to support multiple sample rates.

%description -l ru -n %{name}-config-rates
Пакет содержит конфигурацию для поддержки нескольких частот дискретизации.

%package        config-upmix
Summary:        PipeWire upmixing configuration
Summary(ru):    Конфигурация upmix для PipeWire
License:        MIT
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description -n %{name}-config-upmix
This package contains the configuration files to support upmixing.

%description -l ru -n %{name}-config-upmix
Пакет содержит конфигурацию для поддержки upmix.

%package        config-raop
Summary:        PipeWire configuration enabling RAOP
Summary(ru):    Конфигурация PipeWire для RAOP
License:        MIT
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description -n %{name}-config-raop
This package contains the configuration file to enable the RAOP module.

%description -l ru -n %{name}-config-raop
Пакет содержит конфигурацию для включения модуля RAOP.

%prep
%autosetup -p1 -n %{name}-%{version}

%build
%meson \
    -Ddocs=enabled \
    -Dman=enabled \
    -Dgstreamer=enabled \
    -Dlibsystemd=enabled \
    -Dsystemd-user-service=enabled \
    -Dsdl2=disabled \
    -Daudiotestsrc=disabled \
    -Dvideotestsrc=disabled \
    -Dvolume=disabled \
    -Dbluez5-codec-aptx=disabled \
    -Dbluez5-codec-lc3plus=disabled \
    -Dbluez5-codec-lc3=enabled \
    -Dbluez5-codec-ldac-dec=disabled \
    -Dsession-managers=[] \
    -Drtprio-server=60 \
    -Drtprio-client=55 \
    -Drlimits-rtprio=70 \
    -Dsnap=disabled \
    %{!?with_jack:-Dpipewire-jack=disabled} \
    %{!?with_jackserver_plugin:-Djack=disabled} \
    %{!?with_libcamera_plugin:-Dlibcamera=disabled} \
    %{!?with_alsa:-Dpipewire-alsa=disabled} \
    %{?with_vulkan:-Dvulkan=enabled} \
    %{!?with_libmysofa:-Dlibmysofa=disabled} \
    %{!?with_lv2:-Dlv2=disabled} \
    %{!?with_onnx:-Donnxruntime=disabled} \
    %{!?with_roc:-Droc=disabled} \
    %{!?with_ffado:-Dlibffado=disabled} \
    %{nil}
%meson_build

%install
install -p -D -m 0644 %{SOURCE1} %{buildroot}%{_sysusersdir}/pipewire.conf
%meson_install

# RU: Владеем каталогами для дополнений.
# EN: Own directories for drop-in configuration snippets.
install -d -m 0755 %{buildroot}%{_datadir}/pipewire/pipewire.conf.d/
install -d -m 0755 %{buildroot}%{_datadir}/pipewire/client.conf.d/

%if %{with jack}
install -d -m 0755 %{buildroot}%{_sysconfdir}/ld.so.conf.d/
echo %{_libdir}/pipewire-%{apiversion}/jack/ > %{buildroot}%{_sysconfdir}/ld.so.conf.d/pipewire-jack-%{_arch}.conf
%else
rm -f %{buildroot}%{_datadir}/pipewire/jack.conf
%endif

%if %{with alsa}
install -d -m 0755 %{buildroot}%{_sysconfdir}/alsa/conf.d/
cp -p %{buildroot}%{_datadir}/alsa/alsa.conf.d/50-pipewire.conf %{buildroot}%{_sysconfdir}/alsa/conf.d/50-pipewire.conf
cp -p %{buildroot}%{_datadir}/alsa/alsa.conf.d/99-pipewire-default.conf %{buildroot}%{_sysconfdir}/alsa/conf.d/99-pipewire-default.conf
%endif

%if !%{with pulse}
rm -f %{buildroot}%{_bindir}/pipewire-pulse
rm -f %{buildroot}%{_userunitdir}/pipewire-pulse.*
rm -f %{buildroot}%{_datadir}/pipewire/pipewire-pulse.conf
%endif

%if %{with pulse}
install -d -m 0755 %{buildroot}%{_datadir}/pipewire/pipewire-pulse.conf.d/
ln -s ../pipewire-pulse.conf.avail/20-upmix.conf %{buildroot}%{_datadir}/pipewire/pipewire-pulse.conf.d/20-upmix.conf
%endif

# Конфиги-аддоны

ln -s ../pipewire.conf.avail/10-rates.conf %{buildroot}%{_datadir}/pipewire/pipewire.conf.d/10-rates.conf
ln -s ../pipewire.conf.avail/20-upmix.conf %{buildroot}%{_datadir}/pipewire/pipewire.conf.d/20-upmix.conf
ln -s ../client.conf.avail/20-upmix.conf %{buildroot}%{_datadir}/pipewire/client.conf.d/20-upmix.conf
ln -s ../pipewire.conf.avail/50-raop.conf %{buildroot}%{_datadir}/pipewire/pipewire.conf.d/50-raop.conf

%find_lang %{name}

%check
%meson_test

%post
%systemd_user_post pipewire.service
%systemd_user_post pipewire.socket

%files
%license LICENSE COPYING
%doc README.md NEWS
%{_userunitdir}/pipewire.*
%{_userunitdir}/filter-chain.*
%{_bindir}/pipewire
%{_bindir}/pipewire-avb
%{_bindir}/pipewire-aes67
%{_bindir}/pipewire-vulkan
%{_mandir}/man1/pipewire.1*
%dir %{_datadir}/pipewire/
%dir %{_datadir}/pipewire/pipewire.conf.d/
%{_datadir}/pipewire/pipewire.conf
%{_datadir}/pipewire/pipewire.conf.avail/10-rates.conf
%{_datadir}/pipewire/pipewire.conf.avail/20-upmix.conf
%{_datadir}/pipewire/pipewire-pulse.conf.avail/20-upmix.conf
%{_datadir}/pipewire/pipewire.conf.avail/50-raop.conf
%{_datadir}/pipewire/minimal.conf
%{_datadir}/pipewire/filter-chain.conf
%{_datadir}/pipewire/filter-chain/*.conf
%{_datadir}/pipewire/pipewire-avb.conf
%{_datadir}/pipewire/pipewire-aes67.conf
%{_datadir}/pipewire/pipewire-vulkan.conf
%{_mandir}/man5/pipewire.conf.5*
%{_mandir}/man5/pipewire-filter-chain.conf.5*
%config(noreplace) %{_sysconfdir}/security/limits.d/*.conf
%{_sysusersdir}/pipewire.conf
 
%files libs -f %{name}.lang
%license LICENSE COPYING
%doc README.md
%{_libdir}/libpipewire-%{apiversion}.so.*
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-access.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-adapter.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-avb.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-client-device.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-client-node.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-combine-stream.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-echo-cancel.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-fallback-sink.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-filter-chain.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-link-factory.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-loopback.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-metadata.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-netjack2-driver.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-netjack2-manager.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-parametric-equalizer.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-pipe-tunnel.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-portal.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-profiler.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-protocol-native.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-protocol-pulse.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-protocol-simple.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-pulse-tunnel.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-raop-discover.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-raop-sink.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-rtkit.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-rtp-sap.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-rtp-session.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-rtp-sink.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-rtp-source.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-rt.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-session-manager.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-snapcast-discover.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-spa-device-factory.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-spa-device.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-spa-node-factory.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-spa-node.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-vban-send.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-vban-recv.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-zeroconf-discover.so
%dir %{_datadir}/alsa-card-profile/
%dir %{_datadir}/alsa-card-profile/mixer/
%{_datadir}/alsa-card-profile/mixer/paths/
%{_datadir}/alsa-card-profile/mixer/profile-sets/
%dir %{_datadir}/spa-0.2/
%{_datadir}/spa-0.2/bluez5/bluez-hardware.conf
%{_prefix}/lib/udev/rules.d/90-pipewire-alsa.rules
%dir %{_libdir}/spa-%{spaversion}
%{_libdir}/spa-%{spaversion}/aec/
%{_libdir}/spa-%{spaversion}/alsa/
%{_libdir}/spa-%{spaversion}/audioconvert/
%{_libdir}/spa-%{spaversion}/audiomixer/
%{_libdir}/spa-%{spaversion}/avb/
%{_libdir}/spa-%{spaversion}/bluez5/
%{_libdir}/spa-%{spaversion}/control/
%{_libdir}/spa-%{spaversion}/filter-graph/libspa-filter-graph.so
%{_libdir}/spa-%{spaversion}/filter-graph/libspa-filter-graph-plugin-builtin.so
%{_libdir}/spa-%{spaversion}/filter-graph/libspa-filter-graph-plugin-ebur128.so
%{_libdir}/spa-%{spaversion}/filter-graph/libspa-filter-graph-plugin-ladspa.so
%{_libdir}/spa-%{spaversion}/support/
%{_libdir}/spa-%{spaversion}/v4l2/
%{_libdir}/spa-%{spaversion}/videoconvert/
%{_libdir}/spa-%{spaversion}/libspa.so
%{_datadir}/pipewire/client.conf
%dir %{_datadir}/pipewire/client.conf.d/
%{_datadir}/pipewire/client.conf.avail/20-upmix.conf
%{_mandir}/man5/pipewire-client.conf.5.gz
%{_mandir}/man7/pipewire-props.7.gz
%{_mandir}/man7/libpipewire-module-access.7.gz
%{_mandir}/man7/libpipewire-module-adapter.7.gz
%{_mandir}/man7/libpipewire-module-avb.7.gz
%{_mandir}/man7/libpipewire-module-client-device.7.gz
%{_mandir}/man7/libpipewire-module-client-node.7.gz
%{_mandir}/man7/libpipewire-module-combine-stream.7.gz
%{_mandir}/man7/libpipewire-module-echo-cancel.7.gz
%{_mandir}/man7/libpipewire-module-example-filter.7.gz
%{_mandir}/man7/libpipewire-module-example-sink.7.gz
%{_mandir}/man7/libpipewire-module-example-source.7.gz
%{_mandir}/man7/libpipewire-module-fallback-sink.7.gz
%{_mandir}/man7/libpipewire-module-ffado-driver.7.gz
%{_mandir}/man7/libpipewire-module-filter-chain.7.gz
%{_mandir}/man7/libpipewire-module-jack-tunnel.7.gz
%{_mandir}/man7/libpipewire-module-jackdbus-detect.7.gz
%{_mandir}/man7/libpipewire-module-link-factory.7.gz
%{_mandir}/man7/libpipewire-module-loopback.7.gz
%{_mandir}/man7/libpipewire-module-metadata.7.gz
%{_mandir}/man7/libpipewire-module-netjack2-driver.7.gz
%{_mandir}/man7/libpipewire-module-netjack2-manager.7.gz
%{_mandir}/man7/libpipewire-module-parametric-equalizer.7.gz
%{_mandir}/man7/libpipewire-module-pipe-tunnel.7.gz
%{_mandir}/man7/libpipewire-module-portal.7.gz
%{_mandir}/man7/libpipewire-module-profiler.7.gz
%{_mandir}/man7/libpipewire-module-protocol-native.7.gz
%{_mandir}/man7/libpipewire-module-protocol-pulse.7.gz
%{_mandir}/man7/libpipewire-module-protocol-simple.7.gz
%{_mandir}/man7/libpipewire-module-pulse-tunnel.7.gz
%{_mandir}/man7/libpipewire-module-raop-discover.7.gz
%{_mandir}/man7/libpipewire-module-raop-sink.7.gz
%{_mandir}/man7/libpipewire-module-roc-sink.7.gz
%{_mandir}/man7/libpipewire-module-roc-source.7.gz
%{_mandir}/man7/libpipewire-module-rt.7.gz
%{_mandir}/man7/libpipewire-module-rtp-sap.7.gz
%{_mandir}/man7/libpipewire-module-rtp-session.7.gz
%{_mandir}/man7/libpipewire-module-rtp-sink.7.gz
%{_mandir}/man7/libpipewire-module-rtp-source.7.gz
%{_mandir}/man7/libpipewire-module-spa-node-factory.7.gz
%{_mandir}/man7/libpipewire-module-snapcast-discover.7.gz
%{_mandir}/man7/libpipewire-module-vban-recv.7.gz
%{_mandir}/man7/libpipewire-module-x11-bell.7.gz
%{_mandir}/man7/libpipewire-modules.7.gz
%{_mandir}/man7/libpipewire-module-session-manager.7.gz
%{_mandir}/man7/libpipewire-module-spa-device-factory.7.gz
%{_mandir}/man7/libpipewire-module-spa-device.7.gz
%{_mandir}/man7/libpipewire-module-spa-node.7.gz
%{_mandir}/man7/libpipewire-module-vban-send.7.gz
%{_mandir}/man7/libpipewire-module-zeroconf-discover.7.gz
%{_mandir}/man7/pipewire-pulse-module-alsa-sink.7.gz
%{_mandir}/man7/pipewire-pulse-module-alsa-source.7.gz
%{_mandir}/man7/pipewire-pulse-module-always-sink.7.gz
%{_mandir}/man7/pipewire-pulse-module-combine-sink.7.gz
%{_mandir}/man7/pipewire-pulse-module-device-manager.7.gz
%{_mandir}/man7/pipewire-pulse-module-device-restore.7.gz
%{_mandir}/man7/pipewire-pulse-module-echo-cancel.7.gz
%{_mandir}/man7/pipewire-pulse-module-gsettings.7.gz
%{_mandir}/man7/pipewire-pulse-module-jackdbus-detect.7.gz
%{_mandir}/man7/pipewire-pulse-module-ladspa-sink.7.gz
%{_mandir}/man7/pipewire-pulse-module-ladspa-source.7.gz
%{_mandir}/man7/pipewire-pulse-module-loopback.7.gz
%{_mandir}/man7/pipewire-pulse-module-native-protocol-tcp.7.gz
%{_mandir}/man7/pipewire-pulse-module-null-sink.7.gz
%{_mandir}/man7/pipewire-pulse-module-pipe-sink.7.gz
%{_mandir}/man7/pipewire-pulse-module-pipe-source.7.gz
%{_mandir}/man7/pipewire-pulse-module-raop-discover.7.gz
%{_mandir}/man7/pipewire-pulse-module-remap-sink.7.gz
%{_mandir}/man7/pipewire-pulse-module-remap-source.7.gz
%{_mandir}/man7/pipewire-pulse-module-roc-sink-input.7.gz
%{_mandir}/man7/pipewire-pulse-module-roc-sink.7.gz
%{_mandir}/man7/pipewire-pulse-module-roc-source.7.gz
%{_mandir}/man7/pipewire-pulse-module-rtp-recv.7.gz
%{_mandir}/man7/pipewire-pulse-module-rtp-send.7.gz
%{_mandir}/man7/pipewire-pulse-module-simple-protocol-tcp.7.gz
%{_mandir}/man7/pipewire-pulse-module-stream-restore.7.gz
%{_mandir}/man7/pipewire-pulse-module-switch-on-connect.7.gz
%{_mandir}/man7/pipewire-pulse-module-tunnel-sink.7.gz
%{_mandir}/man7/pipewire-pulse-module-tunnel-source.7.gz
%{_mandir}/man7/pipewire-pulse-module-virtual-sink.7.gz
%{_mandir}/man7/pipewire-pulse-module-virtual-source.7.gz
%{_mandir}/man7/pipewire-pulse-module-x11-bell.7.gz
%{_mandir}/man7/pipewire-pulse-module-zeroconf-discover.7.gz
%{_mandir}/man7/pipewire-pulse-module-zeroconf-publish.7.gz
%{_mandir}/man7/pipewire-pulse-modules.7.gz
%{_mandir}/man1/pipewire-pulse.1.gz
%{_mandir}/man1/pw-jack.1.gz
%{_mandir}/man5/pipewire-jack.conf.5.gz
%{_mandir}/man5/pipewire-pulse.conf.5.gz

%files gstreamer
%{_libdir}/gstreamer-1.0/libgstpipewire.*
 
%files devel
%{_libdir}/libpipewire-%{apiversion}.so
%{_includedir}/pipewire-%{apiversion}/
%{_includedir}/spa-%{spaversion}/
%{_libdir}/pkgconfig/libpipewire-%{apiversion}.pc
%{_libdir}/pkgconfig/libspa-%{spaversion}.pc
 
%files doc
%doc README.md NEWS
%{_datadir}/doc/pipewire/html
 
%files utils
%{_bindir}/pw-cat
%{_bindir}/pw-cli
%{_bindir}/pw-config
%{_bindir}/pw-container
%{_bindir}/pw-dot
%{_bindir}/pw-dsdplay
%{_bindir}/pw-dump
%{_bindir}/pw-encplay
%{_bindir}/pw-link
%{_bindir}/pw-loopback
%{_bindir}/pw-metadata
%{_bindir}/pw-mididump
%{_bindir}/pw-midiplay
%{_bindir}/pw-midirecord
%{_bindir}/pw-midi2play
%{_bindir}/pw-midi2record
%{_bindir}/pw-mon
%{_bindir}/pw-play
%{_bindir}/pw-profiler
%{_bindir}/pw-record
%{_bindir}/pw-reserve
%{_bindir}/pw-sysex
%{_bindir}/pw-top
%{_mandir}/man1/pw-cat.1*
%{_mandir}/man1/pw-cli.1*
%{_mandir}/man1/pw-config.1*
%{_mandir}/man1/pw-container.1*
%{_mandir}/man1/pw-dot.1*
%{_mandir}/man1/pw-dump.1*
%{_mandir}/man1/pw-link.1*
%{_mandir}/man1/pw-loopback.1*
%{_mandir}/man1/pw-metadata.1*
%{_mandir}/man1/pw-mididump.1*
%{_mandir}/man1/pw-mon.1*
%{_mandir}/man1/pw-profiler.1*
%{_mandir}/man1/pw-reserve.1*
%{_mandir}/man1/pw-top.1*
%{_mandir}/man1/spa-acp-tool.1*
%{_mandir}/man1/spa-inspect.1*
%{_mandir}/man1/spa-json-dump.1*
%{_mandir}/man1/spa-monitor.1*
%{_mandir}/man1/spa-resample.1*
 
%{_bindir}/spa-acp-tool
%{_bindir}/spa-inspect
%{_bindir}/spa-json-dump
%{_bindir}/spa-monitor
%{_bindir}/spa-resample
 
%if %{with alsa}
%files alsa
%{_libdir}/alsa-lib/libasound_module_pcm_pipewire.so
%{_libdir}/alsa-lib/libasound_module_ctl_pipewire.so
%{_datadir}/alsa/alsa.conf.d/50-pipewire.conf
%{_datadir}/alsa/alsa.conf.d/99-pipewire-default.conf
%config(noreplace) %{_sysconfdir}/alsa/conf.d/50-pipewire.conf
%config(noreplace) %{_sysconfdir}/alsa/conf.d/99-pipewire-default.conf
%endif
 
%if %{with jack}
%files jack-audio-connection-kit-libs
%{_bindir}/pw-jack
%{_mandir}/man1/pw-jack.1*
%{_libdir}/pipewire-%{apiversion}/jack/libjack.so.*
%{_libdir}/pipewire-%{apiversion}/jack/libjacknet.so.*
%{_libdir}/pipewire-%{apiversion}/jack/libjackserver.so.*
%{_datadir}/pipewire/jack.conf
%{_mandir}/man5/pipewire-jack.conf.5*
 
%files jack-audio-connection-kit
%{_sysconfdir}/ld.so.conf.d/pipewire-jack-%{_arch}.conf
 
%files jack-audio-connection-kit-devel
# %{_includedir}/jack/
%{_libdir}/pipewire-%{apiversion}/jack/libjack.so
%{_libdir}/pipewire-%{apiversion}/jack/libjacknet.so
%{_libdir}/pipewire-%{apiversion}/jack/libjackserver.so
# %{_libdir}/pkgconfig/jack.pc
# %{_libdir}/pkgconfig/jackserver.pc
%endif
 
%if %{with jackserver_plugin}
%files plugin-jack
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-jack-tunnel.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-jackdbus-detect.so
%{_libdir}/spa-%{spaversion}/jack/
%endif
 
%if %{with libcamera_plugin}
%files plugin-libcamera
%{_libdir}/spa-%{spaversion}/libcamera/
%endif
 
%if %{with vulkan}
%files plugin-vulkan
%{_libdir}/spa-%{spaversion}/vulkan/
%endif
 
%if %{with pulse}
%files pulseaudio
%{_bindir}/pipewire-pulse
%{_userunitdir}/pipewire-pulse.*
%{_datadir}/pipewire/pipewire-pulse.conf
%dir %{_datadir}/pipewire/pipewire-pulse.conf.d/
%{_datadir}/pipewire/pipewire-pulse.conf.avail/20-upmix.conf
%{_datadir}/glib-2.0/schemas/org.freedesktop.pulseaudio.gschema.xml
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-protocol-pulse.so
%{_mandir}/man1/pipewire-pulse.1*
%{_mandir}/man5/pipewire-pulse.conf.5.gz
%{_mandir}/man7/pipewire-pulse-module-alsa-sink.7.gz
%{_mandir}/man7/pipewire-pulse-module-alsa-source.7.gz
%{_mandir}/man7/pipewire-pulse-module-always-sink.7.gz
%{_mandir}/man7/pipewire-pulse-module-combine-sink.7.gz
%{_mandir}/man7/pipewire-pulse-module-device-manager.7.gz
%{_mandir}/man7/pipewire-pulse-module-device-restore.7.gz
%{_mandir}/man7/pipewire-pulse-module-echo-cancel.7.gz
%{_mandir}/man7/pipewire-pulse-module-gsettings.7.gz
%{_mandir}/man7/pipewire-pulse-module-jackdbus-detect.7.gz
%{_mandir}/man7/pipewire-pulse-module-ladspa-sink.7.gz
%{_mandir}/man7/pipewire-pulse-module-ladspa-source.7.gz
%{_mandir}/man7/pipewire-pulse-module-loopback.7.gz
%{_mandir}/man7/pipewire-pulse-module-native-protocol-tcp.7.gz
%{_mandir}/man7/pipewire-pulse-module-null-sink.7.gz
%{_mandir}/man7/pipewire-pulse-module-pipe-sink.7.gz
%{_mandir}/man7/pipewire-pulse-module-pipe-source.7.gz
%{_mandir}/man7/pipewire-pulse-module-raop-discover.7.gz
%{_mandir}/man7/pipewire-pulse-module-remap-sink.7.gz
%{_mandir}/man7/pipewire-pulse-module-remap-source.7.gz
%{_mandir}/man7/pipewire-pulse-module-roc-sink-input.7.gz
%{_mandir}/man7/pipewire-pulse-module-roc-sink.7.gz
%{_mandir}/man7/pipewire-pulse-module-roc-source.7.gz
%{_mandir}/man7/pipewire-pulse-module-rtp-recv.7.gz
%{_mandir}/man7/pipewire-pulse-module-rtp-send.7.gz
%{_mandir}/man7/pipewire-pulse-module-simple-protocol-tcp.7.gz
%{_mandir}/man7/pipewire-pulse-module-stream-restore.7.gz
%{_mandir}/man7/pipewire-pulse-module-switch-on-connect.7.gz
%{_mandir}/man7/pipewire-pulse-module-tunnel-sink.7.gz
%{_mandir}/man7/pipewire-pulse-module-tunnel-source.7.gz
%{_mandir}/man7/pipewire-pulse-module-virtual-sink.7.gz
%{_mandir}/man7/pipewire-pulse-module-virtual-source.7.gz
%{_mandir}/man7/pipewire-pulse-module-x11-bell.7.gz
%{_mandir}/man7/pipewire-pulse-module-zeroconf-discover.7.gz
%{_mandir}/man7/pipewire-pulse-module-zeroconf-publish.7.gz
%{_mandir}/man7/pipewire-pulse-modules.7.gz
%endif
 
%if %{with v4l2}
%files v4l2
%{_bindir}/pw-v4l2
%{_libdir}/pipewire-%{apiversion}/v4l2/libpw-v4l2.so
%{_mandir}/man1/pw-v4l2.1*
%endif
 
%files module-x11
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-x11-bell.so
 
%if %{with ffado}
%files module-ffado
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-ffado-driver.so
%endif
 
%if %{with roc}
%files module-roc
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-roc-sink.so
%{_libdir}/pipewire-%{apiversion}/libpipewire-module-roc-source.so
%endif
 
%if %{with libmysofa}
%files module-filter-chain-sofa
%{_libdir}/spa-%{spaversion}/filter-graph/libspa-filter-graph-plugin-sofa.so
%endif
 
%if %{with lv2}
%files module-filter-chain-lv2
%{_libdir}/spa-%{spaversion}/filter-graph/libspa-filter-graph-plugin-lv2.so
%endif
 
%if %{with onnx}
%files module-filter-chain-onnx
%{_libdir}/spa-%{spaversion}/filter-graph/libspa-filter-graph-plugin-onnx.so
%endif
 
%files config-rates
%{_datadir}/pipewire/pipewire.conf.d/10-rates.conf
 
%files config-upmix
%{_datadir}/pipewire/pipewire.conf.d/20-upmix.conf
%{_datadir}/pipewire/client.conf.d/20-upmix.conf
%if %{with pulse}
%{_datadir}/pipewire/pipewire-pulse.conf.d/20-upmix.conf
%endif
 
%files config-raop
%{_datadir}/pipewire/pipewire.conf.d/50-raop.conf

%changelog
* Wed Jan 28 2026 NiceOS Team <niceos@ncsgp.ru> - 1.5.85-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
