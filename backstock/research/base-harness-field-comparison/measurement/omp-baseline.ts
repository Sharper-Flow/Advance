import { createAgentSession, SettingsManager } from "@oh-my-pi/pi-coding-agent";
const r:any = await createAgentSession({ cwd: "/tmp/omp-w", disableExtensionDiscovery: true } as any);
const s:any = r.session;
const sp = s.baseSystemPrompt ?? s.systemPrompt;
const text = typeof sp==="string"?sp:JSON.stringify(sp);
console.log("SYSPROMPT chars", text.length);
const tools:any[] = s.agent?.state?.tools ?? s.tools ?? [];
console.log("tool count", tools.length);
let tot=0; for (const t of tools){ const j=JSON.stringify({name:t.name,description:t.description,parameters:t.parameters}); tot+=j.length; console.log(t.name,j.length); }
console.log("TOOLSCHEMA chars", tot);
await Bun.write("/tmp/omp-sp.txt", text);
process.exit(0);
