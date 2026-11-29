import { defineRpc } from "@getpaseo/plugin";
import { z } from "zod";

const installationId = z.string().uuid();
export const PushEdition = z.enum(["paseo", "yunzhi"]);
export type PushEdition = z.infer<typeof PushEdition>;
const edition = PushEdition.optional();
export const RegisterInput = z.object({
  installationId,
  edition,
  serverId: z.string().trim().min(1).max(200),
  token: z.string().trim().min(1).max(4096),
  foreground: z.boolean(),
});
export const Result = z.object({
  ready: z.boolean(),
  message: z.string(),
  // Supported routing protocol, not configured accounts. `ready` applies to the requested edition.
  editions: z.array(PushEdition).optional(),
});
export const serviceStatus = defineRpc({
  name: "service.status",
  input: z.object({ edition }),
  output: Result,
});
export const registerDevice = defineRpc({
  name: "device.register",
  input: RegisterInput,
  output: Result,
});
export const revokeDevice = defineRpc({
  name: "device.revoke",
  input: z.object({ installationId, edition }),
  output: Result,
});
export const testDevice = defineRpc({
  name: "device.test",
  input: z.object({ installationId, edition }),
  output: Result,
});
