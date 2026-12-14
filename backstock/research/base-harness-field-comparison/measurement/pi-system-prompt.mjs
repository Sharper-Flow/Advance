import * as pi from "@earendil-works/pi-coding-agent";
import * as sp from "/tmp/pi-run/node_modules/@earendil-works/pi-coding-agent/dist/core/system-prompt.js";
const cwd="/tmp/pi-run/w";
const defs=[pi.createReadToolDefinition,pi.createBashToolDefinition,pi.createEditToolDefinition,pi.createWriteToolDefinition].map(f=>f(cwd));
const fn = sp.buildSystemPrompt;
const out = fn({cwd, selectedTools:defs.map(d=>d.name), toolSnippets:Object.fromEntries(defs.map(d=>[d.name,d.promptSnippet??""])), toolGuidelines:Object.fromEntries(defs.map(d=>[d.name,d.promptGuidelines??[]]))});
const t = typeof out==="string"?out:JSON.stringify(out);
console.log("chars",t.length); console.log(t);
