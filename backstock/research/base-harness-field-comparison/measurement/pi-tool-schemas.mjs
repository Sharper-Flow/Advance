import * as pi from "@earendil-works/pi-coding-agent";
const cwd = process.argv[2];
const defs = [pi.createReadToolDefinition, pi.createBashToolDefinition, pi.createEditToolDefinition, pi.createWriteToolDefinition].map(f=>f(cwd));
const all = [...defs, pi.createGrepToolDefinition(cwd), pi.createFindToolDefinition(cwd), pi.createLsToolDefinition(cwd)];
const ser = d => JSON.stringify({name:d.name,description:d.description,parameters:d.parameters});
const sum = a => a.reduce((n,d)=>n+ser(d).length,0);
console.log("default4 tool schema chars", sum(defs), defs.map(d=>[d.name,ser(d).length]));
console.log("7 tools chars", sum(all));
const sp = pi.buildSystemPrompt ? pi.buildSystemPrompt({cwd, toolSnippets:Object.fromEntries(defs.map(d=>[d.name,d.promptSnippet??d.description?.split("\n")[0]])), toolGuidelines:Object.fromEntries(defs.map(d=>[d.name,d.promptGuidelines??[]]))}) : null;
console.log("buildSystemPrompt exported:", !!pi.buildSystemPrompt);
if (sp) { const t = typeof sp==="string"?sp:JSON.stringify(sp); console.log("system prompt chars", t.length); console.log(t.slice(0,1500)); }
