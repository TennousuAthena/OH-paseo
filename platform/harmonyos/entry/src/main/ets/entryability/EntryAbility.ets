import { AbilityConstant, ConfigurationConstant, UIAbility, Want } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { window } from '@kit.ArkUI';
import { webview } from '@kit.ArkWeb';
import { harmonyPush } from '../push/HarmonyPush';

const DOMAIN = 0x0001;
const TAG = 'OHPaseo';

export default class EntryAbility extends UIAbility {
  onCreate(want: Want, launchParam: AbilityConstant.LaunchParam): void {
    hilog.info(DOMAIN, TAG, 'EntryAbility onCreate');
    harmonyPush.initialize(this, want);
    webview.WebviewController.customizeSchemes([{
      schemeName: 'paseo',
      isSupportCORS: true,
      isSupportFetch: true,
      isStandard: true,
      isSecure: true,
      isCodeCacheSupported: true
    }]);
  }

  onNewWant(want: Want, launchParam: AbilityConstant.LaunchParam): void {
    harmonyPush.receiveWant(want);
  }

  onForeground(): void { harmonyPush.setForeground(true); }

  onBackground(): void { harmonyPush.setForeground(false); }

  onDestroy(): void { harmonyPush.destroy(); }

  onWindowStageCreate(windowStage: window.WindowStage): void {
    hilog.info(DOMAIN, TAG, 'onWindowStageCreate');
    windowStage.loadContent('pages/Paseo', (err) => {
      if (err.code) {
        hilog.error(DOMAIN, TAG, `loadContent failed: ${JSON.stringify(err)}`);
        return;
      }
      // The compositor shows the window background while the UI relayouts
      // during rotation; leaving it at the default white flashes in dark mode.
      // Paseo follows the system theme by default and the page-level sync in
      // Paseo.ets keeps this aligned with the live web palette afterwards.
      try {
        const dark = this.context.config.colorMode === ConfigurationConstant.ColorMode.COLOR_MODE_DARK;
        windowStage.getMainWindowSync().setWindowBackgroundColor(dark ? '#FF181B1A' : '#FFFFFFFF');
        hilog.info(DOMAIN, TAG, `window background set, dark=${dark}`);
      } catch (cause) {
        hilog.warn(DOMAIN, TAG, `setWindowBackgroundColor failed: ${JSON.stringify(cause)}`);
      }
      hilog.info(DOMAIN, TAG, 'loadContent succeeded');
    });
  }
}
