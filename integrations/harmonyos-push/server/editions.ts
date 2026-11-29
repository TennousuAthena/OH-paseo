import type { PushEdition } from "../shared/rpc.ts";
import type { HuaweiSender, PushMessage, SendResult } from "./huawei.ts";

// Application identities are server-owned, never supplied by a client RPC.
export const PUSH_BRANDS = {
  paseo: { name: "Paseo", action: "moe.kiwi.ohpaseo.PUSH_OPEN" },
  yunzhi: { name: "云智工坊", action: "moe.kiwi.yunzhiworkshop.PUSH_OPEN" },
} as const satisfies Record<PushEdition, { name: string; action: string }>;

export interface PushSender {
  status(edition?: PushEdition): { ready: boolean; message: string };
  send(message: PushMessage, signal: AbortSignal): Promise<SendResult>;
}

export class EditionSender implements PushSender {
  constructor(private senders: Partial<Record<PushEdition, HuaweiSender>>) {}

  status(edition: PushEdition = "paseo") {
    return (
      this.senders[edition]?.status(edition) ?? {
        ready: false,
        message: `${PUSH_BRANDS[edition].name}的推送服务尚未配置。`,
      }
    );
  }

  async send(message: PushMessage, signal: AbortSignal): Promise<SendResult> {
    const edition = message.edition ?? "paseo";
    const sender = this.senders[edition];
    if (!sender) {
      return { accepted: false, invalidToken: false, message: this.status(edition).message };
    }
    return sender.send(message, signal);
  }
}
