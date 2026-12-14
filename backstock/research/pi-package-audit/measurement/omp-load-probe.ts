// Load one Pi package into omp 19.5.1 via the SDK (no model call), report load errors,
// tool count and schema size, and the system-prompt delta from before_agent_start.
import { createAgentSession } from "@oh-my-pi/pi-coding-agent";
const ext = process.argv[2];
const work = process.argv[3];
const r: any = await createAgentSession({ cwd: work, disableExtensionDiscovery: true, additionalExtensionPaths: ext ? [ext] : [] } as any);
const s: any = r.session;
const er = r.extensionsResult ?? {};
console.log("RESULT_KEYS", Object.keys(r).join(","));
if (er.errors) for (const e of er.errors) console.log("LOAD_ERROR", e.path, String(e.error).slice(0, 300));
if (er.extensions) console.log("EXT_LOADED", er.extensions.length);
const tools: any[] = s.agent?.state?.tools ?? [];
let tot = 0; const names: string[] = [];
for (const t of tools) { tot += JSON.stringify({ name: t.name, description: t.description, parameters: t.parameters }).length; names.push(t.name); }
console.log("TOOLS", tools.length, "SCHEMA_CHARS", tot);
console.log("TOOL_NAMES", names.join(","));
for (const e of (er.extensions??[])) { const t=[...(e.tools?.keys?.()??[])]; if (t.length) console.log("EXT_TOOLS", e.path, t.join(","), [...e.tools.values()].map((x:any)=>JSON.stringify({n:x.definition?.name,d:x.definition?.description,p:x.definition?.parameters}).length).reduce((a:number,b:number)=>a+b,0)); }
const base: string[] = s.baseSystemPromptBlocks ?? (Array.isArray(s.systemPrompt) ? s.systemPrompt : [String(s.baseSystemPrompt ?? s.systemPrompt ?? "")]);
const baseLen = base.join("").length;
console.log("BASE_SP_CHARS", baseLen);
const runner = s.extensionRunner;
if (runner) {
  try {
    const res: any = await runner.emitBeforeAgentStart("Explain the architecture of this repo", undefined, base);
    const sp = res?.systemPrompt;
    const len = sp == null ? baseLen : (Array.isArray(sp) ? sp.join("").length : String(sp).length);
    console.log("BAS_SP_CHARS", len, "DELTA", len - baseLen, "TYPE", sp == null ? "none" : Array.isArray(sp) ? "array" : typeof sp);
    if (sp) console.log("BAS_TAIL", JSON.stringify((Array.isArray(sp)?sp.join("\n<BLOCK>\n"):String(sp)).slice(-260)));
    if (sp && !Array.isArray(sp)) console.log("BAS_STRING_HEAD", JSON.stringify(String(sp).slice(0, 160)));
  } catch (e) { console.log("BAS_ERROR", String(e).slice(0, 300)); }
}
process.exit(0);
