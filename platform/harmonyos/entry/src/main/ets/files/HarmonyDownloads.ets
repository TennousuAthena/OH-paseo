import { webview } from '@kit.ArkWeb';
import { common } from '@kit.AbilityKit';
import { fileIo, fileUri, picker } from '@kit.CoreFileKit';
import { filePreview } from '@kit.PreviewKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

const DOMAIN = 0x0006;
const TAG = 'OHPaseoFiles';
// Only files the bundled app builds itself. Remote pages and sandboxed previews have other origins.
const APP_BLOB_PREFIX = 'blob:paseo://app/';

interface DownloadRequest {
  id: string;
  action: string;
}

export const harmonyPreviewSupported: boolean = canIUse('SystemCapability.FileManagement.FilePreview.Core');

function safeFileName(suggested: string): string {
  const name = suggested.replace(/[\/\\\u0000-\u001f]/g, '_').trim();
  return name.length === 0 || name === '.' || name === '..' ? 'download' : name;
}

function availableName(folder: string, name: string): string {
  const dot = name.lastIndexOf('.');
  const base = dot > 0 ? name.slice(0, dot) : name;
  const extension = dot > 0 ? name.slice(dot) : '';
  let candidate = name;
  for (let copy = 1; fileIo.accessSync(`${folder}/${candidate}`); copy++) {
    candidate = `${base} (${copy})${extension}`;
  }
  return candidate;
}

/**
 * Receives the page's downloads. Without a delegate ArkWeb cancels every download.
 * A file is saved to the public Download folder, or only previewed when the page asks for that.
 * The page registers its request under the blob URL and hears back through `paseo-file-result`.
 */
export class HarmonyDownloads {
  private readonly controller: webview.WebviewController;
  private readonly delegate: webview.WebDownloadDelegate = new webview.WebDownloadDelegate();
  private ui: UIContext | null = null;

  constructor(controller: webview.WebviewController) {
    this.controller = controller;
  }

  attach(ui: UIContext): void {
    this.ui = ui;
    this.clearCache();
    this.delegate.onBeforeDownload((item: webview.WebDownloadItem) => this.begin(item));
    this.delegate.onDownloadUpdated((_: webview.WebDownloadItem) => {});
    this.delegate.onDownloadFinish((item: webview.WebDownloadItem) => {
      this.finish(item.getUrl(), item.getFullPath());
    });
    this.delegate.onDownloadFailed((item: webview.WebDownloadItem) => {
      this.fail(item.getUrl(), item.getLastErrorCode());
    });
    this.controller.setDownloadDelegate(this.delegate);
  }

  private context(): common.UIAbilityContext {
    return this.ui!.getHostContext() as common.UIAbilityContext;
  }

  private cacheRoot(): string {
    return `${this.context().cacheDir}/downloads`;
  }

  // Copies kept for previewing only live until the next launch.
  private clearCache(): void {
    try {
      if (fileIo.accessSync(this.cacheRoot())) fileIo.rmdirSync(this.cacheRoot());
    } catch (error) {
      hilog.warn(DOMAIN, TAG, 'Could not clear downloads: %{public}d', (error as BusinessError).code);
    }
  }

  private begin(item: webview.WebDownloadItem): void {
    if (!item.getUrl().startsWith(APP_BLOB_PREFIX)) {
      hilog.warn(DOMAIN, TAG, 'Refused a download from outside the app');
      item.cancel();
      return;
    }
    try {
      const folder = `${this.cacheRoot()}/${item.getGuid()}`;
      fileIo.mkdirSync(folder, true);
      item.start(`${folder}/${safeFileName(item.getSuggestedFileName())}`);
    } catch (error) {
      item.cancel();
      this.fail(item.getUrl(), (error as BusinessError).code);
    }
  }

  private async readRequest(url: string): Promise<DownloadRequest | null> {
    try {
      const encoded = await this.controller.runJavaScript(
        `JSON.stringify((window.__PASEO_HARMONY_DOWNLOADS__ || {})[${JSON.stringify(url)}] || null)`);
      // runJavaScript JSON-encodes the returned string once more.
      const request = JSON.parse(JSON.parse(encoded) as string) as DownloadRequest | null;
      return request && /^[a-f0-9-]{36}$/.test(request.id) ? request : null;
    } catch (_) {
      return null;
    }
  }

  private async report(request: DownloadRequest | null, ok: boolean): Promise<void> {
    if (!request) return;
    try {
      await this.controller.runJavaScript(`window.dispatchEvent(new CustomEvent('paseo-file-result', {
        detail: { id: ${JSON.stringify(request.id)}, ok: ${ok} }
      }))`);
    } catch (_) { /* The requesting document may have closed. */ }
  }

  private async finish(url: string, path: string): Promise<void> {
    const request = await this.readRequest(url);
    const previewOnly = request !== null && request.action === 'preview';
    let ok = true;
    try {
      if (previewOnly) await this.preview(path);
      else await this.save(path);
    } catch (error) {
      ok = false;
      hilog.warn(DOMAIN, TAG, 'File handling failed: %{public}d', (error as BusinessError).code);
      this.toast(previewOnly ? $r('app.string.preview_failed') : $r('app.string.download_failed'));
    }
    await this.report(request, ok);
  }

  private async fail(url: string, code: number): Promise<void> {
    hilog.warn(DOMAIN, TAG, 'Download failed: %{public}d', code);
    const request = await this.readRequest(url);
    if (!request) return;
    this.toast($r('app.string.download_failed'));
    await this.report(request, false);
  }

  private async save(source: string): Promise<void> {
    const options = new picker.DocumentSaveOptions();
    // Creates and grants this app's own folder under Download, without showing a picker.
    options.pickerMode = picker.DocumentPickerMode.DOWNLOAD;
    const uris = await new picker.DocumentViewPicker(this.context()).save(options);
    if (uris.length === 0) throw new Error('No download folder');
    const folder = new fileUri.FileUri(uris[0]).path;
    const name = availableName(folder, source.slice(source.lastIndexOf('/') + 1));
    await fileIo.copyFile(source, `${folder}/${name}`);
    this.announce(name, source);
  }

  private async preview(path: string): Promise<void> {
    if (!harmonyPreviewSupported) throw new Error('Preview unavailable');
    const file: filePreview.PreviewInfo = {
      title: path.slice(path.lastIndexOf('/') + 1),
      // The app's own copy: a Download folder URI cannot be passed on to the preview window.
      uri: fileUri.getUriFromPath(path),
      mimeType: ''
    };
    await filePreview.openPreview(this.context(), file);
  }

  private async openSaved(path: string): Promise<void> {
    try {
      await this.preview(path);
    } catch (error) {
      hilog.warn(DOMAIN, TAG, 'Preview failed: %{public}d', (error as BusinessError).code);
      this.toast($r('app.string.preview_failed'));
    }
  }

  // Files shows the app's folder under Download by the app's name, not its bundle name.
  private announce(name: string, source: string): void {
    const resources = this.context().resourceManager;
    const folder = resources.getStringSync($r('app.string.download_folder').id);
    const app = resources.getStringSync($r('app.string.app_name').id);
    this.ui!.showAlertDialog({
      title: $r('app.string.download_saved_title'),
      message: `${name}\n${folder} › ${app}`,
      primaryButton: { value: $r('app.string.download_done'), action: () => {} },
      secondaryButton: {
        value: $r('app.string.download_open'),
        enabled: harmonyPreviewSupported,
        action: () => { this.openSaved(source); }
      }
    });
  }

  private toast(message: Resource): void {
    this.ui!.getPromptAction().showToast({ message: message });
  }
}
