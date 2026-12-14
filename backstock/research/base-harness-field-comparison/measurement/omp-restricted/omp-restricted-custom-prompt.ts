import { createAgentSession } from "@oh-my-pi/pi-coding-agent";
const cfgs: Record<string, string[] | undefined> = {
  default: undefined,
  minimal4: ["read", "edit", "write", "bash"],
  minimal2: ["read", "bash"],
  none: [],
};
const name = process.argv[2];
const r: any = await createAgentSession({ cwd: process.cwd(), disableExtensionDiscovery: true, toolNames: cfgs[name], systemPrompt: ["P".repeat(1200)] } as any);
const s: any = r.session;
const sp = s.baseSystemPrompt ?? s.systemPrompt;
const text = typeof sp === "string" ? sp : JSON.stringify(sp);
const tools: any[] = s.agent?.state?.tools ?? s.tools ?? [];
let tot = 0; const per: string[] = [];
for (const t of tools) { const j = JSON.stringify({ name: t.name, description: t.description, parameters: t.parameters }); tot += j.length; per.push(`${t.name}:${j.length}`); }
console.log(JSON.stringify({ cfg: name, sysChars: text.length, toolCount: tools.length, toolChars: tot, total: text.length + tot, per }));
await Bun.write(`/tmp/ompm/sp-${name}.txt`, text);
process.exit(0);
