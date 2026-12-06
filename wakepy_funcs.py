"""مولّد تلقائياً — مكتبة wakepy لـ APL.

مكتبة wakepy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wakepy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WAKEPY_FUNCS = {
    "واكيبي_دبوس_ادابتيرس_جيبني_D_بوس_نوت_فاوند_خطأ": "wakepy.dbus_adapters.jeepney.DBusNotFoundError",
    "واكيبي_دبوس_ادابتيرس_جيبني_جيبني_D_بوس_ادابتير": "wakepy.dbus_adapters.jeepney.JeepneyDBusAdapter",
    "واكيبي_دبوس_ادابتيرس_جيبني_جيبني_D_بوس_ادابتير_أغلق_كونيكتيون": "wakepy.dbus_adapters.jeepney.JeepneyDBusAdapter.close_connection",
    "واكيبي_دبوس_ادابتيرس_جيبني_جيبني_D_بوس_ادابتير_بروسيس": "wakepy.dbus_adapters.jeepney.JeepneyDBusAdapter.process",
    "واكيبي_كور_اكتيفاتيونريسولت_اكتيفاتيون_نتيجة": "wakepy.core.activationresult.ActivationResult",
    "واكيبي_كور_اكتيفاتيونريسولت_بروبينج_ريسولتس": "wakepy.core.activationresult.ProbingResults",
    "واكيبي_كور_اكتيفاتيونريسولت_ميثود_اكتيفاتيون_نتيجة": "wakepy.core.activationresult.MethodActivationResult",
    "واكيبي_كور_اكتيفاتيونريسولت_ميثود_اكتيفاتيون_نتيجة_جلب_ستاتوس_سطر": "wakepy.core.activationresult.MethodActivationResult.get_status_line",
    "واكيبي_كور_اكتيفاتيونريسولت_ميثود_اكتيفاتيون_نتيجة_جلب_ستاتوس_نص": "wakepy.core.activationresult.MethodActivationResult.get_status_string",
    "واكيبي_كور_بريوريتيزاتيون_وردير_ميثودس_حسب_بريوريتي": "wakepy.core.prioritization.order_methods_by_priority",
    "واكيبي_كور_بلاتفورم_جلب_بلاتفورم_ديبوج_معلومات": "wakepy.core.platform.get_platform_debug_info",
    "واكيبي_كور_بلاتفورم_جلب_بلاتفورم_ديبوج_معلومات_قاموس": "wakepy.core.platform.get_platform_debug_info_dict",
    "واكيبي_كور_بلاتفورم_جلب_بلاتفورم_سوبورتيد": "wakepy.core.platform.get_platform_supported",
    "واكيبي_كور_بلاتفورم_جلب_كورينت_بلاتفورم": "wakepy.core.platform.get_current_platform",
    "واكيبي_كور_بلاتفورم_جلب_يتك_وس_ريليس": "wakepy.core.platform.get_etc_os_release",
    "واكيبي_كور_بلاتفورم_هل_بسد": "wakepy.core.platform.is_bsd",
    "واكيبي_كور_بلاتفورم_هل_فريبسد": "wakepy.core.platform.is_freebsd",
    "واكيبي_كور_بلاتفورم_هل_لينوكس": "wakepy.core.platform.is_linux",
    "واكيبي_كور_بلاتفورم_هل_ماكوس": "wakepy.core.platform.is_macos",
    "واكيبي_كور_بلاتفورم_هل_نوافذ": "wakepy.core.platform.is_windows",
    "واكيبي_كور_بلاتفورم_هل_ونكنون": "wakepy.core.platform.is_unknown",
    "واكيبي_كور_بلاتفورم_هل_ونيكس_ليك_فوس": "wakepy.core.platform.is_unix_like_foss",
    "واكيبي_كور_دبوس_D_بوس_ادابتير": "wakepy.core.dbus.DBusAdapter",
    "واكيبي_كور_دبوس_D_بوس_ادابتير_أغلق_كونيكتيون": "wakepy.core.dbus.DBusAdapter.close_connection",
    "واكيبي_كور_دبوس_D_بوس_ادابتير_أغلق_كونيكتيونس": "wakepy.core.dbus.DBusAdapter.close_connections",
    "واكيبي_كور_دبوس_D_بوس_ادابتير_بروسيس": "wakepy.core.dbus.DBusAdapter.process",
    "واكيبي_كور_دبوس_D_بوس_ادريس": "wakepy.core.dbus.DBusAddress",
    "واكيبي_كور_دبوس_D_بوس_ميثود": "wakepy.core.dbus.DBusMethod",
    "واكيبي_كور_دبوس_D_بوس_ميثود_إلى_استدعاء": "wakepy.core.dbus.DBusMethod.to_call",
    "واكيبي_كور_دبوس_D_بوس_ميثود_استدعاء": "wakepy.core.dbus.DBusMethodCall",
    "واكيبي_كور_دبوس_D_بوس_ميثود_استدعاء_جلب_كوارجس": "wakepy.core.dbus.DBusMethodCall.get_kwargs",
    "واكيبي_كور_دبوس_D_بوس_ميثود_كومبليتيلي_ديفينيد": "wakepy.core.dbus.DBusMethod.completely_defined",
    "واكيبي_كور_دبوس_D_بوس_ميثود_من": "wakepy.core.dbus.DBusMethod.of",
    "واكيبي_كور_دبوس_جلب_افتراضي_دبوس_ادابتير": "wakepy.core.dbus.get_default_dbus_adapter",
    "واكيبي_كور_دبوس_جلب_دبوس_ادابتير": "wakepy.core.dbus.get_dbus_adapter",
    "واكيبي_كور_ريجيستري_جلب_ميثود": "wakepy.core.registry.get_method",
    "واكيبي_كور_ريجيستري_جلب_ميثودس": "wakepy.core.registry.get_methods",
    "واكيبي_كور_ريجيستري_جلب_ميثودس_فور_نمط": "wakepy.core.registry.get_methods_for_mode",
    "واكيبي_كور_ريجيستري_ريجيستير_ميثود": "wakepy.core.registry.register_method",
    "واكيبي_كور_ريجيستري_ميثود_ريجيستري_خطأ": "wakepy.core.registry.MethodRegistryError",
    "واكيبي_كور_سترينوم_نص_ينوم": "wakepy.core.strenum.StrEnum",
    "واكيبي_كور_سترينوم_نص_ينوم_ميتا": "wakepy.core.strenum.StrEnumMeta",
    "واكيبي_كور_كونستانتس_بلاتفورم_نوع": "wakepy.core.constants.PlatformType",
    "واكيبي_كور_كونستانتس_بوس_نوع": "wakepy.core.constants.BusType",
    "واكيبي_كور_كونستانتس_ستاج_اسم": "wakepy.core.constants.StageName",
    "واكيبي_كور_كونستانتس_نمط_اسم": "wakepy.core.constants.ModeName",
    "واكيبي_كور_كونستانتس_يدينتيفيد_بلاتفورم_نوع": "wakepy.core.constants.IdentifiedPlatformType",
    "واكيبي_كور_ميثود_D_بوس_استدعاء_خطأ": "wakepy.core.method.DBusCallError",
    "واكيبي_كور_ميثود_تري_ينتير_اند_هيرتبيت": "wakepy.core.method.try_enter_and_heartbeat",
    "واكيبي_كور_ميثود_عطّل_ميثود": "wakepy.core.method.deactivate_method",
    "واكيبي_كور_ميثود_فعّل_ميثود": "wakepy.core.method.activate_method",
    "واكيبي_كور_ميثود_كانيوس_فيلس": "wakepy.core.method.caniuse_fails",
    "واكيبي_كور_ميثود_ميثود": "wakepy.core.method.Method",
    "واكيبي_كور_ميثود_ميثود_اوتكوم": "wakepy.core.method.MethodOutcome",
    "واكيبي_كور_ميثود_ميثود_بروسيس_دبوس_استدعاء": "wakepy.core.method.Method.process_dbus_call",
    "واكيبي_كور_ميثود_ميثود_كانيوس": "wakepy.core.method.Method.caniuse",
    "واكيبي_كور_ميثود_ميثود_معلومات": "wakepy.core.method.MethodInfo",
    "واكيبي_كور_ميثود_ميثود_هل_وناميد": "wakepy.core.method.Method.is_unnamed",
    "واكيبي_كور_ميثود_ميثود_هيرتبيت": "wakepy.core.method.Method.heartbeat",
    "واكيبي_كور_ميثود_ميثود_يكسيت_نمط": "wakepy.core.method.Method.exit_mode",
    "واكيبي_كور_ميثود_ميثود_ينتير_نمط": "wakepy.core.method.Method.enter_mode",
    "واكيبي_كور_ميثود_يملك_هيرتبيت": "wakepy.core.method.has_heartbeat",
    "واكيبي_كور_ميثود_يملك_يكسيت": "wakepy.core.method.has_exit",
    "واكيبي_كور_ميثود_يملك_ينتير": "wakepy.core.method.has_enter",
    "واكيبي_كور_نمط_إنشاء_نمط_بارامس": "wakepy.core.mode.create_mode_params",
    "واكيبي_كور_نمط_اكتيفاتيون_خطأ": "wakepy.core.mode.ActivationError",
    "واكيبي_كور_نمط_اكتيفاتيون_وارنينج": "wakepy.core.mode.ActivationWarning",
    "واكيبي_كور_نمط_ثريد_سافيتي_وارنينج": "wakepy.core.mode.ThreadSafetyWarning",
    "واكيبي_كور_نمط_جلب_سيليكتيد_ميثودس": "wakepy.core.mode.get_selected_methods",
    "واكيبي_كور_نمط_جلوبال_موديس": "wakepy.core.mode.global_modes",
    "واكيبي_كور_نمط_سيليكت_ميثودس": "wakepy.core.mode.select_methods",
    "واكيبي_كور_نمط_كورينت_نمط": "wakepy.core.mode.current_mode",
    "واكيبي_كور_نمط_كونتيكست_الريدي_ينتيريد_خطأ": "wakepy.core.mode.ContextAlreadyEnteredError",
    "واكيبي_كور_نمط_موديكاونت": "wakepy.core.mode.modecount",
    "واكيبي_كور_نمط_نمط": "wakepy.core.mode.Mode",
    "واكيبي_كور_نمط_نمط_بروب_كل_ميثودس": "wakepy.core.mode.Mode.probe_all_methods",
    "واكيبي_كور_نمط_نمط_يكسيت": "wakepy.core.mode.ModeExit",
    "واكيبي_كور_نمط_نو_كورينت_نمط_خطأ": "wakepy.core.mode.NoCurrentModeError",
    "واكيبي_كور_نمط_نو_ميثودس_وارنينج": "wakepy.core.mode.NoMethodsWarning",
    "واكيبي_كور_نمط_هاندل_اكتيفاتيون_فيل": "wakepy.core.mode.handle_activation_fail",
    "واكيبي_كور_نمط_ونريكوجنيزيد_ميثود_ناميس": "wakepy.core.mode.UnrecognizedMethodNames",
    "واكيبي_كور_هيرتبيت_هيرتبيت": "wakepy.core.heartbeat.Heartbeat",
    "واكيبي_كور_هيرتبيت_هيرتبيت_إيقاف": "wakepy.core.heartbeat.Heartbeat.stop",
    "واكيبي_كور_هيرتبيت_هيرتبيت_بدء": "wakepy.core.heartbeat.Heartbeat.start",
    "واكيبي_كور_وتيلس_هل_ينف_فار_تروثي": "wakepy.core.utils.is_env_var_truthy",
    "واكيبي_موديس_كيب_بريسينتينج": "wakepy.modes.keep.presenting",
    "واكيبي_موديس_كيب_رونينج": "wakepy.modes.keep.running",
    "واكيبي_ميثودس_جنوم_جنوم_سيسيون_ماناجير_نو_سوسبيند": "wakepy.methods.gnome.GnomeSessionManagerNoSuspend",
    "واكيبي_ميثودس_جنوم_جنوم_سيسيون_ماناجير_نو_يدل": "wakepy.methods.gnome.GnomeSessionManagerNoIdle",
    "واكيبي_ميثودس_جنوم_جنوم_علم": "wakepy.methods.gnome.GnomeFlag",
    "واكيبي_ميثودس_فريديسكتوب_فريديسكتوب_بوير_ماناجيمينت_ينهيبيت": "wakepy.methods.freedesktop.FreedesktopPowerManagementInhibit",
    "واكيبي_ميثودس_فريديسكتوب_فريديسكتوب_بوير_ماناجيمينت_ينهيبيت_كانيوس": "wakepy.methods.freedesktop.FreedesktopPowerManagementInhibit.caniuse",
    "واكيبي_ميثودس_فريديسكتوب_فريديسكتوب_سكرين_سافير_ينهيبيت": "wakepy.methods.freedesktop.FreedesktopScreenSaverInhibit",
    "واكيبي_ميثودس_فريديسكتوب_فريديسكتوب_ينهيبيتور_ويث_كوكي_ميثود": "wakepy.methods.freedesktop.FreedesktopInhibitorWithCookieMethod",
    "واكيبي_ميثودس_فريديسكتوب_فريديسكتوب_ينهيبيتور_ويث_كوكي_ميثود_يكسيت_نمط": "wakepy.methods.freedesktop.FreedesktopInhibitorWithCookieMethod.exit_mode",
    "واكيبي_ميثودس_فريديسكتوب_فريديسكتوب_ينهيبيتور_ويث_كوكي_ميثود_ينتير_نمط": "wakepy.methods.freedesktop.FreedesktopInhibitorWithCookieMethod.enter_mode",
    "واكيبي_ميثودس_ماكوس_كافينات_كيب_بريسينتينج": "wakepy.methods.macos.CaffeinateKeepPresenting",
    "واكيبي_ميثودس_ماكوس_كافينات_كيب_رونينج": "wakepy.methods.macos.CaffeinateKeepRunning",
    "واكيبي_ميثودس_نوافذ_أعلام": "wakepy.methods.windows.Flags",
    "واكيبي_ميثودس_نوافذ_نوافذ_ضبط_ثريد_يكسيكوتيون_حالة": "wakepy.methods.windows.WindowsSetThreadExecutionState",
    "واكيبي_ميثودس_نوافذ_نوافذ_ضبط_ثريد_يكسيكوتيون_حالة_يكسيت_نمط": "wakepy.methods.windows.WindowsSetThreadExecutionState.exit_mode",
    "واكيبي_ميثودس_نوافذ_نوافذ_ضبط_ثريد_يكسيكوتيون_حالة_ينتير_نمط": "wakepy.methods.windows.WindowsSetThreadExecutionState.enter_mode",
    "واكيبي_ميثودس_نوافذ_نوافذ_كيب_بريسينتينج": "wakepy.methods.windows.WindowsKeepPresenting",
    "واكيبي_ميثودس_نوافذ_نوافذ_كيب_رونينج": "wakepy.methods.windows.WindowsKeepRunning",
}

WAKEPY_CONSTS = {
    "واكيبي_كور_اكتيفاتيونريسولت_واكيبي_FAKE_سوكسيس_ميثود": "wakepy.core.activationresult.WAKEPY_FAKE_SUCCESS_METHOD",
    "واكيبي_كور_بريوريتيزاتيون_كورينت_بلاتفورم": "wakepy.core.prioritization.CURRENT_PLATFORM",
    "واكيبي_كور_بريوريتيزاتيون_واكيبي_FAKE_سوكسيس_ميثود": "wakepy.core.prioritization.WAKEPY_FAKE_SUCCESS_METHOD",
    "واكيبي_كور_بلاتفورم_ETC_LSB_ريليس_PATH": "wakepy.core.platform.ETC_LSB_RELEASE_PATH",
    "واكيبي_كور_بلاتفورم_ETC_OS_ريليس_PATH": "wakepy.core.platform.ETC_OS_RELEASE_PATH",
    "واكيبي_كور_بلاتفورم_كورينت_بلاتفورم": "wakepy.core.platform.CURRENT_PLATFORM",
    "واكيبي_كور_كورينت_بلاتفورم": "wakepy.core.CURRENT_PLATFORM",
    "واكيبي_كور_كونستانتس_بلاتفورم_نوع_ANY": "wakepy.core.constants.PlatformType.ANY",
    "واكيبي_كور_كونستانتس_بلاتفورم_نوع_BSD": "wakepy.core.constants.PlatformType.BSD",
    "واكيبي_كور_كونستانتس_بلاتفورم_نوع_LINUX": "wakepy.core.constants.PlatformType.LINUX",
    "واكيبي_كور_كونستانتس_بلاتفورم_نوع_MACOS": "wakepy.core.constants.PlatformType.MACOS",
    "واكيبي_كور_كونستانتس_بلاتفورم_نوع_UNIX_LIKE_FOSS": "wakepy.core.constants.PlatformType.UNIX_LIKE_FOSS",
    "واكيبي_كور_كونستانتس_بلاتفورم_نوع_فريبسد": "wakepy.core.constants.PlatformType.FREEBSD",
    "واكيبي_كور_كونستانتس_بلاتفورم_نوع_نوافذ": "wakepy.core.constants.PlatformType.WINDOWS",
    "واكيبي_كور_كونستانتس_بلاتفورم_نوع_ونكنون": "wakepy.core.constants.PlatformType.UNKNOWN",
    "واكيبي_كور_كونستانتس_بوس_نوع_سيستيم": "wakepy.core.constants.BusType.SYSTEM",
    "واكيبي_كور_كونستانتس_بوس_نوع_سيسيون": "wakepy.core.constants.BusType.SESSION",
    "واكيبي_كور_كونستانتس_ستاج_اسم_NONE": "wakepy.core.constants.StageName.NONE",
    "واكيبي_كور_كونستانتس_ستاج_اسم_اكتيفاتيون": "wakepy.core.constants.StageName.ACTIVATION",
    "واكيبي_كور_كونستانتس_ستاج_اسم_بلاتفورم_سوبورت": "wakepy.core.constants.StageName.PLATFORM_SUPPORT",
    "واكيبي_كور_كونستانتس_ستاج_اسم_ريكويريمينتس": "wakepy.core.constants.StageName.REQUIREMENTS",
    "واكيبي_كور_كونستانتس_ستاج_اسم_واكيبي_FORCE_فيلور": "wakepy.core.constants.StageName.WAKEPY_FORCE_FAILURE",
    "واكيبي_كور_كونستانتس_نمط_اسم_KEEP_بريسينتينج": "wakepy.core.constants.ModeName.KEEP_PRESENTING",
    "واكيبي_كور_كونستانتس_نمط_اسم_KEEP_رونينج": "wakepy.core.constants.ModeName.KEEP_RUNNING",
    "واكيبي_كور_كونستانتس_واكيبي_FAKE_سوكسيس_ميثود": "wakepy.core.constants.WAKEPY_FAKE_SUCCESS_METHOD",
    "واكيبي_كور_كونستانتس_يدينتيفيد_بلاتفورم_نوع_LINUX": "wakepy.core.constants.IdentifiedPlatformType.LINUX",
    "واكيبي_كور_كونستانتس_يدينتيفيد_بلاتفورم_نوع_MACOS": "wakepy.core.constants.IdentifiedPlatformType.MACOS",
    "واكيبي_كور_كونستانتس_يدينتيفيد_بلاتفورم_نوع_فريبسد": "wakepy.core.constants.IdentifiedPlatformType.FREEBSD",
    "واكيبي_كور_كونستانتس_يدينتيفيد_بلاتفورم_نوع_نوافذ": "wakepy.core.constants.IdentifiedPlatformType.WINDOWS",
    "واكيبي_كور_كونستانتس_يدينتيفيد_بلاتفورم_نوع_ونكنون": "wakepy.core.constants.IdentifiedPlatformType.UNKNOWN",
    "واكيبي_كور_ميثود_كورينت_بلاتفورم": "wakepy.core.method.CURRENT_PLATFORM",
    "واكيبي_كور_ميثود_ميثود_اوتكوم_NOT_يمبليمينتيد": "wakepy.core.method.MethodOutcome.NOT_IMPLEMENTED",
    "واكيبي_كور_ميثود_ميثود_اوتكوم_سوكسيس": "wakepy.core.method.MethodOutcome.SUCCESS",
    "واكيبي_كور_ميثود_ميثود_اوتكوم_فيلور": "wakepy.core.method.MethodOutcome.FAILURE",
    "واكيبي_كور_نمط_كورينت_بلاتفورم": "wakepy.core.mode.CURRENT_PLATFORM",
    "واكيبي_كور_نمط_واكيبي_FAKE_سوكسيس_ميثود": "wakepy.core.mode.WAKEPY_FAKE_SUCCESS_METHOD",
    "واكيبي_ميثودس_جنوم_جنوم_علم_ينهيبيت_AUTO_MOUNT_MEDIA": "wakepy.methods.gnome.GnomeFlag.INHIBIT_AUTO_MOUNT_MEDIA",
    "واكيبي_ميثودس_جنوم_جنوم_علم_ينهيبيت_IDLE": "wakepy.methods.gnome.GnomeFlag.INHIBIT_IDLE",
    "واكيبي_ميثودس_جنوم_جنوم_علم_ينهيبيت_LOG_OUT": "wakepy.methods.gnome.GnomeFlag.INHIBIT_LOG_OUT",
    "واكيبي_ميثودس_جنوم_جنوم_علم_ينهيبيت_سوسبيند": "wakepy.methods.gnome.GnomeFlag.INHIBIT_SUSPEND",
    "واكيبي_ميثودس_جنوم_جنوم_علم_ينهيبيت_سويتش_USER": "wakepy.methods.gnome.GnomeFlag.INHIBIT_SWITCH_USER",
    "واكيبي_ميثودس_فريديسكتوب_KDE": "wakepy.methods.freedesktop.KDE",
    "واكيبي_ميثودس_فريديسكتوب_XDG_سيسيون_ديسكتوب": "wakepy.methods.freedesktop.XDG_SESSION_DESKTOP",
    "واكيبي_ميثودس_فريديسكتوب_XFCE": "wakepy.methods.freedesktop.XFCE",
    "واكيبي_ميثودس_ماكوس_PIPE": "wakepy.methods.macos.PIPE",
    "واكيبي_ميثودس_نوافذ_ES_ديسبلي_ريكويريد": "wakepy.methods.windows.ES_DISPLAY_REQUIRED",
    "واكيبي_ميثودس_نوافذ_ES_سيستيم_ريكويريد": "wakepy.methods.windows.ES_SYSTEM_REQUIRED",
    "واكيبي_ميثودس_نوافذ_ES_كونتينواوس": "wakepy.methods.windows.ES_CONTINUOUS",
    "واكيبي_ميثودس_نوافذ_أعلام_KEEP_بريسينتينج": "wakepy.methods.windows.Flags.KEEP_PRESENTING",
    "واكيبي_ميثودس_نوافذ_أعلام_KEEP_رونينج": "wakepy.methods.windows.Flags.KEEP_RUNNING",
    "واكيبي_ميثودس_نوافذ_أعلام_ريليس": "wakepy.methods.windows.Flags.RELEASE",
}

IMPORT_MODULES = ['wakepy', 'wakepy.core', 'wakepy.core.activationresult', 'wakepy.core.constants', 'wakepy.core.dbus', 'wakepy.core.heartbeat', 'wakepy.core.method', 'wakepy.core.mode', 'wakepy.core.platform', 'wakepy.core.prioritization', 'wakepy.core.registry', 'wakepy.core.strenum', 'wakepy.core.utils', 'wakepy.dbus_adapters.jeepney', 'wakepy.methods.freedesktop', 'wakepy.methods.gnome', 'wakepy.methods.macos', 'wakepy.methods.windows', 'wakepy.modes.keep']
IMPORT_CHECK = r"(?<![\w.])(?:wakepy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WAKEPY_HELP = [
    "# wakepy - مكتبة wakepy للغة APL",
]

_WAKEPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wakepy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WAKEPY_CONSTS:
        return WAKEPY_CONSTS[word]
    if word in WAKEPY_FUNCS:
        return WAKEPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WAKEPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WAKEPY_TOKEN.sub(_wakepy_replace, text)
