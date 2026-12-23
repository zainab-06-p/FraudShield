"""React source lives here to keep the original project layout. Build in memory."""

from pathlib import Path
import subprocess


def bundle():
    folder = Path(__file__).resolve().parent
    compiler = """const js = require('esbuild').buildSync({
        stdin:{contents:require('fs').readFileSync(0,'utf8'),loader:'jsx',resolveDir:process.cwd()},
        bundle:true,write:false,minify:true
    });process.stdout.write(js.outputFiles[0].contents)"""
    return subprocess.run(
        ["node", "-e", compiler],
        input=jsx.encode("utf8"),
        cwd=folder,
        stdout=subprocess.PIPE,
        check=True,
    ).stdout


page = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width,initial-scale=1"/>
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='9' fill='%236b4aea'/%3E%3Cpath d='M16 4L27 9V15Q27 23 16 28Q5 23 5 15V9Z' fill='none' stroke='white' stroke-width='2'/%3E%3Cpath d='M11 15L15 19L22 12' fill='none' stroke='white' stroke-width='2.5'/%3E%3C/svg%3E"><title>PrismWatch · CFIN</title>
<style>
* {
  box-sizing: border-box;
}
:root {
  --purple: #6b4aea;
  --ink: #172039;
  --dim: #69758c;
  --line: #e6e9f3;
  --mint: #078c78;
  --card: #fff;
  color: var(--ink);
  background: #f5f6fb;
  font:
    14px/1.5 "Segoe UI",
    Arial,
    sans-serif;
}
body,
h1,
h2,
h3,
p {
  margin: 0;
}
button,
input,
select {
  font: inherit;
  color: inherit;
}
button,
select,
input {
  border: 1px solid var(--line);
  border-radius: 9px;
  background: var(--card);
  padding: 9px 13px;
  min-width: 0;
}
button,
select {
  cursor: pointer;
}
button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 7px;
  font-weight: 600;
  transition: 0.15s;
}
button:hover {
  filter: brightness(0.96);
  border-color: #aca1ef;
}
button:disabled {
  opacity: 0.42;
  cursor: default;
}
svg {
  vertical-align: middle;
  flex-shrink: 0;
}
a {
  color: var(--purple);
}
button.primary {
  background: var(--purple);
  color: white;
  border-color: transparent;
  box-shadow: 0 3px 7px #6140b924;
}
button.link {
  background: none;
  border: 0;
  color: var(--purple);
  padding: 4px;
  font-size: 13px;
}
h1 {
  font-size: 29px;
  letter-spacing: -1px;
  line-height: 1.2;
}
h2 {
  font-size: 17px;
  letter-spacing: -0.35px;
}
h3 {
  font-size: 15px;
}
small,
.sub {
  color: var(--dim);
  font-size: 13px;
}
.sub {
  margin-top: 5px;
}
.row,
.spread,
.actions {
  display: flex;
  align-items: center;
  gap: 10px;
}
.spread {
  justify-content: space-between;
}
.wrap,
.actions {
  flex-wrap: wrap;
}
.stack {
  display: grid;
  gap: 18px;
  min-width: 0;
}
.panel {
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 17px;
  padding: 21px;
  min-width: 0;
  box-shadow: 0 3px 10px #21356704;
}
.grid {
  display: grid;
  gap: 18px;
  grid-template-columns: minmax(0, 1.53fr) minmax(340px, 1fr);
}
.equal {
  grid-template-columns: repeat(2, minmax(0, 1fr));
}
.stats {
  display: grid;
  gap: 16px;
  grid-template-columns: repeat(4, minmax(0, 1fr));
}
.stat {
  padding: 18px 19px;
}
.num {
  font-size: 31px;
  font-weight: 680;
  letter-spacing: -1.1px;
  line-height: 1.25;
  margin: 8px 0 5px;
  font-variant-numeric: tabular-nums;
}
.badge,
.glyph {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  justify-content: center;
  font-size: 12px;
  font-weight: 600;
  border-radius: 20px;
  color: var(--mint);
  background: #e2f8f1;
  padding: 4px 10px;
  white-space: nowrap;
}
.glyph {
  width: 36px;
  height: 36px;
  border-radius: 11px;
  padding: 0;
}
.purple {
  color: #6842e8;
  background: #f0ebff;
}
.blue {
  color: #3174dc;
  background: #e6f1ff;
}
.red {
  color: #cf415f;
  background: #ffebef;
}
.dot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: currentColor;
  display: inline-block;
}
aside {
  position: fixed;
  left: 0;
  top: 0;
  bottom: 0;
  width: 222px;
  display: flex;
  flex-direction: column;
  background: linear-gradient(165deg, #161935, #11132c 76%, #201d44);
  color: #b7bdd7;
  padding: 24px 14px;
  overflow: auto;
  z-index: 3;
}
.brand {
  font-size: 21px;
  color: white;
  font-weight: 700;
  letter-spacing: -0.6px;
  padding: 0 9px 26px;
}
.logo {
  display: grid;
  place-items: center;
  background: linear-gradient(150deg, #a383ff, #6040ed);
  width: 36px;
  height: 38px;
  border-radius: 12px;
  box-shadow: 0 0 24px #7c51ff55;
}
aside button {
  background: none;
  border: 1px solid transparent;
  justify-content: flex-start;
  color: inherit;
  padding: 12px 13px;
  gap: 12px;
  font-weight: 500;
  margin: 2px 0;
  width: 100%;
}
aside button:hover {
  background: #ffffff0d;
  border-color: transparent;
}
aside button.on {
  background: linear-gradient(105deg, #7450ef, #6040d4);
  color: white;
  box-shadow: 0 4px 20px #5642c333;
}
.caption {
  letter-spacing: 1.5px;
  font-size: 10px;
  text-transform: uppercase;
  font-weight: 700;
  margin: 20px 14px 9px;
  color: #858baa;
}
.foot {
  margin-top: auto;
  padding: 20px 11px 0;
}
.foot small {
  color: #969dbf;
}
.foot .dot {
  color: #48dfbf;
  box-shadow: 0 0 9px #48dfbf88;
}
main {
  margin-left: 222px;
}
header {
  height: 66px;
  padding: 0 3%;
  background: var(--card);
  border-bottom: 1px solid var(--line);
}
.body {
  max-width: 1560px;
  margin: auto;
  padding: 27px 3% 40px;
}
.title {
  margin-bottom: 23px;
}
.icon {
  background: none;
  border: none;
  padding: 7px;
}
.legend {
  font-size: 12px;
  color: var(--dim);
  gap: 17px;
  margin: 15px 0 8px;
}
.legend i {
  display: inline-block;
  width: 9px;
  height: 9px;
  border-radius: 3px;
  margin-right: 6px;
}
.chart {
  height: 236px;
  margin-left: -12px;
  font-size: 11px;
}
.chart text {
  fill: var(--dim);
}
.recharts-default-tooltip {
  color: #172039;
  border-radius: 10px;
  font-size: 13px;
}
.space {
  position: relative;
  overflow: hidden;
  color: #fff;
  background: radial-gradient(
    ellipse at 52% 55%,
    #422999 0,
    #241956 45%,
    #151535 85%
  );
  border-color: #302558;
  display: flex;
  flex-direction: column;
  isolation: isolate;
}
.space:before {
  content: "";
  position: absolute;
  inset: 0;
  background-image: radial-gradient(#b6aaff33 0.8px, transparent 0.9px);
  background-size: 19px 19px;
  z-index: -1;
}
.space small {
  color: #cbc5ed;
}
.space button {
  background: #ffffff10;
  color: white;
  border: 1px solid #ffffff26;
  padding: 7px 9px;
}
.scene {
  width: 100%;
  height: 238px;
  touch-action: none;
  cursor: grab;
  overflow: visible;
  flex: 1;
}
.scene:active {
  cursor: grabbing;
}
.scene g[role] {
  cursor: pointer;
  outline-offset: 4px;
}
.scene g[role]:hover circle,
.scene g[role]:focus circle {
  stroke: white;
  stroke-width: 2px;
}
.scene text {
  user-select: none;
  pointer-events: none;
}
.space .badge {
  background: #a9fff61b;
  color: #7ff4e1;
}
.detail {
  line-height: 1.7;
}
.scroll {
  overflow: auto;
  margin-top: 13px;
}
table {
  width: 100%;
  border-collapse: collapse;
  white-space: nowrap;
  text-align: left;
  font-size: 13px;
}
td,
th {
  border-bottom: 1px solid var(--line);
  padding: 13px 12px;
}
th {
  font-size: 12px;
  color: var(--dim);
  font-weight: 600;
  background: color-mix(in srgb, var(--line) 35%, transparent);
}
tr:last-child td {
  border: 0;
}
tbody tr.click {
  cursor: pointer;
}
tr.click:hover {
  background: #8268ff0d;
}
.mono {
  font-family: Consolas, monospace;
  font-weight: 600;
}
.bar {
  width: 58px;
  height: 6px;
  overflow: hidden;
  background: var(--line);
  border-radius: 10px;
}
.bar div {
  height: 100%;
  border-radius: inherit;
}
.filters {
  margin-top: 18px;
}
.filters input {
  max-width: 100%;
}
.backdrop {
  position: fixed;
  inset: 0;
  background: #11173366;
  z-index: 8;
  display: flex;
  justify-content: flex-end;
}
.drawer {
  width: min(485px, 100%);
  background: var(--card);
  height: 100%;
  overflow: auto;
  padding: 27px;
  box-shadow: -10px 0 40px #16163525;
}
.boxed {
  padding: 14px;
  border: 1px solid var(--line);
  border-radius: 11px;
}
.line {
  margin: 13px 0;
  padding: 0 0 13px;
  border-bottom: 1px solid var(--line);
}
input[type="range"] {
  width: 100%;
  accent-color: var(--purple);
}
form label {
  display: grid;
  gap: 6px;
}
.notice {
  padding: 12px 16px;
  border-radius: 12px;
  background: #eee9ff;
  color: #5036ab;
}
.error {
  color: #bb2950;
  background: #ffe5ea;
}
.menu {
  display: none;
}
.large .scene {
  height: 415px;
  min-height: 390px;
}
.dark {
  --ink: #e9ebff;
  --dim: #b0b8d2;
  --card: #1e2340;
  --line: #343957;
  --purple: #997eff;
  background: #12162e;
  color-scheme: dark;
}
.dark .primary {
  background: #6644df;
}
@media (max-width: 1150px) {
  aside {
    width: 193px;
    padding-inline: 9px;
  }
  main {
    margin-left: 193px;
  }
  .grid {
    grid-template-columns: minmax(0, 1.35fr) minmax(300px, 1fr);
  }
  .panel {
    padding: 16px;
  }
  .stat .sub {
    font-size: 12px;
  }
  .stats {
    gap: 10px;
  }
  .num {
    font-size: 26px;
  }
  .glyph {
    width: 29px;
    height: 29px;
  }
  .stat {
    padding: 15px;
  }
  .stat .spread {
    gap: 3px;
  }
}
@media (max-width: 990px) {
  aside {
    display: none;
  }
  aside.open {
    display: flex;
    width: 222px;
    box-shadow: 0 0 0 100vw #11173366;
  }
  .menu {
    display: flex;
  }
  main {
    margin: 0;
  }
  .grid {
    grid-template-columns: minmax(0, 1fr) minmax(295px, 1fr);
  }
}
@media (max-width: 760px) {
  .stats,
  .grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
  .grid {
    grid-template-columns: minmax(0, 1fr);
  }
  .title {
    align-items: start;
    flex-direction: column;
  }
  .body {
    padding: 20px 14px;
  }
  .hide {
    display: none;
  }
  h1 {
    font-size: 25px;
  }
  .stat {
    padding: 12px;
  }
  .stat .glyph {
    width: 24px;
    height: 24px;
  }
  .stat .glyph svg {
    width: 16px;
  }
  .stat small {
    font-size: 11px;
  }
  .num {
    font-size: 24px;
  }
  .panel h2 {
    font-size: 16px;
  }
  .space .scene {
    min-height: 220px;
  }
  header {
    height: 57px;
  }
  .drawer {
    padding: 18px;
  }
  .spread {
    flex-wrap: wrap;
  }
  .chart {
    height: 210px;
  }
  .actions button {
    font-size: 13px;
  }
}
.welcome {
  position: relative;
  overflow: hidden;
  isolation: isolate;
  display: grid;
  grid-template-columns: 51% 49%;
  align-items: center;
  min-height: 410px;
  color: #fff;
  border-radius: 24px;
  background:
    radial-gradient(
      ellipse 34% 61% at 76% 56%,
      #7450fc 0%,
      #472ba2 42%,
      transparent 95%
    ),
    radial-gradient(ellipse 41% 65% at 99% 2%, #302768, transparent),
    linear-gradient(125deg, #11132e 8%, #1e164d 61%, #17183f);
  box-shadow: 0 12px 30px #2d207815;
}
.welcome:before,
.welcome:after {
  content: "";
  pointer-events: none;
  position: absolute;
  inset: 0;
  z-index: -1;
}
.welcome:before {
  background-image:
    radial-gradient(#fff9 0.75px, transparent 1.2px),
    radial-gradient(#a899ff99 0.7px, transparent 1.1px);
  background-size:
    83px 73px,
    47px 57px;
  background-position:
    15px 24px,
    4px 2px;
  mask-image: linear-gradient(100deg, transparent 34%, black 79%, transparent);
}
.welcome:after {
  top: 52%;
  left: 18%;
  width: 120%;
  height: 100%;
  background-image:
    linear-gradient(#c4c2ff39 1px, transparent 1px),
    linear-gradient(90deg, #c4c2ff39 1px, transparent 1px);
  background-size: 56px 40px;
  transform: perspective(220px) rotateX(65deg);
  transform-origin: 50% 0;
  mask-image: radial-gradient(
    ellipse 43% 47% at 50% 45%,
    #000 25%,
    transparent 90%
  );
}
.copy {
  padding: clamp(36px, 4.1vw, 64px) 0 clamp(36px, 4.1vw, 64px)
    clamp(28px, 3.8vw, 59px);
  z-index: 1;
}
.eyebrow {
  color: #d2cafb;
  display: flex;
  align-items: center;
  gap: 11px;
  font-size: 11px;
  letter-spacing: 1.75px;
  font-weight: 650;
  text-transform: uppercase;
}
.pulse {
  height: 8px;
  width: 8px;
  border-radius: 50%;
  background: #63f6d3;
  box-shadow:
    0 0 14px #65fcdc,
    0 0 0 4px #64fcdd17;
  flex-shrink: 0;
}
.welcome h1 {
  margin: 20px 0;
  font-size: clamp(46px, 4.55vw, 76px);
  line-height: 1.015;
  letter-spacing: -0.055em;
  font-weight: 700;
}
.welcome h1 span {
  background: linear-gradient(98deg, #b69aff 7%, #c5b5ff 49%, #8bdfff);
  background-clip: text;
  color: transparent;
}
.welcome p {
  max-width: 450px;
  font-size: clamp(14px, 1.13vw, 17px);
  line-height: 1.62;
  color: #c8cae7;
  text-wrap: pretty;
}
.welcome .actions {
  margin-top: 29px;
  gap: 12px;
}
.welcome .actions button {
  padding: 13px 18px;
  border-radius: 11px;
  font-size: 14px;
  transition:
    transform 0.2s ease,
    box-shadow 0.2s;
}
.welcome .actions button:hover {
  transform: translateY(-2px);
  box-shadow: 0 5px 24px #8162ff52;
  filter: none;
}
.welcome .start {
  color: #27175f;
  background: #fff;
  border-color: white;
}
.welcome .ghost {
  color: white;
  background: #ffffff0b;
  border: 1px solid #e4defe54;
}
.studio {
  position: absolute;
  right: 0;
  top: 0;
  bottom: 0;
  width: 50%;
}
.model,
.model:hover {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  border: 0;
  filter: none;
  background: transparent;
  padding: 0;
  touch-action: pan-y;
  cursor: grab;
  outline-offset: -6px;
}
.model:active {
  cursor: grabbing;
}
.model canvas {
  position: absolute;
  inset: 0;
  height: 100%;
  width: 100%;
  pointer-events: none;
}
.sceneControl {
  position: absolute;
  right: 18px;
  bottom: 14px;
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 11px;
  color: #eceaff;
}
.sceneControl span {
  display: flex;
  gap: 6px;
  align-items: center;
  text-shadow: 0 1px 4px #161435;
}
.sceneControl button {
  color: white;
  border: 1px solid #ffffff35;
  border-radius: 50%;
  width: 29px;
  height: 29px;
  background: #19133866;
  padding: 0;
}
.fallback {
  filter: drop-shadow(0 0 27px #ab89ff);
  color: #dfd3ff;
  transform: perspective(550px) rotateY(-20deg);
  animation: floatShield 5s ease-in-out infinite;
}
.fallback svg {
  height: 210px;
  width: 210px;
  fill: #5e37d8;
}
@keyframes floatShield {
  50% {
    transform: perspective(550px) rotateY(16deg) translateY(-9px);
  }
}
.homeHeading {
  margin: 28px 0 15px;
}
.homeHeading h2 {
  font-size: 21px;
  letter-spacing: -0.65px;
}
.launchers,
.more {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 17px;
}
.jump {
  position: relative;
  display: block;
  text-align: left;
  min-width: 0;
  border-radius: 17px;
  padding: 21px;
  box-shadow: 0 3px 9px #24146904;
  transition:
    transform 0.22s,
    box-shadow 0.22s,
    border-color 0.2s;
}
.coral {
  --tone: #f55a80;
}
.iris {
  --tone: #865bf6;
}
.aqua {
  --tone: #13afa4;
}
.jump:hover {
  transform: translateY(-3px);
  border-color: color-mix(in srgb, var(--tone), white 46%);
  box-shadow: 0 10px 26px #31367510;
  filter: none;
}
.jump strong {
  font-size: 16px;
  letter-spacing: -0.35px;
  font-weight: 650;
}
.mark {
  display: grid;
  place-items: center;
  border-radius: 11px;
  width: 37px;
  height: 37px;
  background: color-mix(in srgb, var(--tone) 12%, transparent);
  color: var(--tone);
}
.jumpArrow {
  color: var(--dim);
  transition: transform 0.2s;
}
.jump:hover .jumpArrow {
  transform: translate(2px, -2px);
  color: var(--tone);
}
.readings {
  position: relative;
  margin-top: 18px;
}
.readings b {
  font-weight: 650;
  font-size: 31px;
  letter-spacing: -1.1px;
  line-height: 1.2;
}
.jump small,
.more small {
  display: block;
  font-weight: 400;
  margin-top: 4px;
}
.spark {
  position: absolute;
  right: 0;
  bottom: 1px;
  width: 43%;
  color: var(--tone);
}
.spark svg {
  width: 100%;
  max-height: 69px;
}
.more {
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 16px;
  padding: 15px 0;
  gap: 0;
  margin-top: 18px;
}
.more button {
  display: flex;
  gap: 15px;
  align-items: center;
  justify-content: flex-start;
  text-align: left;
  padding: 6px 24px;
  border: none;
  border-radius: 0;
}
.more button + button {
  border-left: 1px solid var(--line);
}
.more button svg {
  color: var(--dim);
}
.more button svg:last-child {
  margin-left: auto;
}
.more button:hover,
.more button:hover svg {
  color: var(--purple);
  filter: none;
}
.more small {
  margin: 0;
  font-size: 12px;
}
@media (max-width: 1180px) {
  .welcome .actions button {
    font-size: 13px;
    padding: 12px;
  }
  .jump {
    padding: 16px;
  }
  .jump strong {
    font-size: 14px;
  }
  .spark {
    width: 36%;
  }
  .jump small {
    font-size: 12px;
  }
  .launchers {
    gap: 12px;
  }
  .more button {
    padding: 6px 14px;
  }
}
@media (max-width: 900px) {
  .copy {
    padding: 30px 0 30px 25px;
  }
  .eyebrow {
    letter-spacing: 1px;
    font-size: 10px;
  }
  .welcome .actions {
    gap: 7px;
  }
  .welcome .actions button {
    padding: 10px;
    font-size: 12px;
  }
  .jumpArrow {
    display: none;
  }
  .spark {
    width: 32%;
  }
  .more button {
    gap: 9px;
  }
}
@media (max-width: 760px) {
  .welcome {
    grid-template-columns: 1fr;
    border-radius: 19px;
  }
  .welcome:before {
    mask-image: linear-gradient(transparent 36%, black);
  }
  .welcome:after {
    top: 78%;
    left: -10%;
  }
  .copy {
    padding: 28px 22px 0;
  }
  .welcome h1 {
    font-size: clamp(40px, 9vw, 54px);
    margin: 15px 0;
  }
  .welcome .actions {
    margin-top: 20px;
    gap: 8px;
  }
  .welcome .actions button {
    padding: 11px 12px;
  }
  .studio {
    height: clamp(255px, 75vw, 350px);
    position: relative;
    width: 100%;
  }
  .sceneControl {
    right: 12px;
    bottom: 8px;
  }
  .jumpArrow {
    display: block;
  }
  .launchers,
  .more {
    grid-template-columns: 1fr;
  }
  .more {
    padding: 0;
  }
  .more button {
    border-radius: 16px;
    padding: 16px;
  }
  .more button + button {
    border: 0;
    border-top: 1px solid var(--line);
  }
  .jump .readings {
    margin-top: 10px;
  }
  .spark {
    width: 44%;
  }
  .homeHeading {
    margin: 20px 0 12px;
  }
  .homeHeading h2 {
    font-size: 19px;
  }
  .jump strong {
    font-size: 16px;
  }
}
@media (max-width: 390px) {
  .copy {
    padding-inline: 17px;
  }
  .welcome .actions button {
    padding: 10px 8px;
    gap: 4px;
  }
  .eyebrow {
    font-size: 9px;
  }
}
@media (prefers-reduced-motion: reduce) {
  .fallback {
    animation: none;
  }
  .jump,
  .jumpArrow,
  .welcome .actions button {
    transition: none;
  }
  .jump:hover,
  .welcome .actions button:hover {
    transform: none;
  }
}
.welcome:after{opacity:.48;left:31%;width:95%}
.sceneControl span{padding:5px 9px;border-radius:20px;background:#110e39a8;backdrop-filter:blur(8px)}
@media(max-width:760px){.welcome:after{left:-10%;width:120%}.more button+button{border-radius:0}.more button:last-child{border-radius:0 0 16px 16px}}

/* Small screens and touch navigation */
.mobileBrand,.navShade,.closeNav{display:none}
body:has(.backdrop){overflow:hidden}
.drawer,aside{overscroll-behavior:contain}
.scroll{container-type:inline-size}
@container (max-width: 682px){
  table,tbody{display:block;width:100%;white-space:normal}
  thead{position:absolute;width:1px;height:1px;clip-path:inset(50%);overflow:hidden}
  tbody{display:grid;gap:10px}
  tr{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:11px 12px;border:1px solid var(--line);border-radius:13px;padding:14px;align-items:start}
  td{display:block;min-width:0;overflow-wrap:anywhere;border:none;padding:0;font-weight:600;font-size:14px}
  td::before{content:attr(data-label);display:block;font-size:12px;font-weight:400;color:var(--dim);margin-bottom:2px}
  td:first-child{grid-column:1/-1;border-bottom:1px solid var(--line);padding-bottom:9px;color:var(--purple);font-size:15px}
  tr:last-child td:first-child{border-bottom:1px solid var(--line)}
  td:first-child::before{display:inline;margin-right:8px}
  td .badge{white-space:normal}
  td .badge svg{flex-shrink:0}
  .alertsTable tr{grid-template-areas:'id risk' 'bank network' 'type date';align-items:center;gap:4px 6px;padding:12px 13px}
  .alertsTable td{font-weight:500;font-size:13px}
  .alertsTable td:first-child,.alertsTable tr:last-child td:first-child{grid-area:id;border:none;padding:0}
  .alertsTable td::before{display:none}
  .alertsTable td:first-child button{padding:3px 0;font-size:14px;overflow-wrap:anywhere}
  .alertsTable td:nth-child(2){grid-area:bank;font-weight:600}
  .alertsTable td:nth-child(3){grid-area:type}
  .alertsTable td:nth-child(4){grid-area:date;text-align:right}
  .alertsTable td:nth-child(3),.alertsTable td:nth-child(4){color:var(--dim);font-size:12px}
  .alertsTable td:nth-child(5){grid-area:risk}
  .alertsTable td:nth-child(5) .row{justify-content:flex-end;gap:6px}
  .alertsTable td:nth-child(5) .row:before{content:"Risk";color:var(--dim);font-size:12px}
  .alertsTable td:nth-child(5) b{border-bottom:2px solid var(--risk-color)}
  .alertsTable .bar,.alertsTable td:last-child{display:none}
  .alertsTable td:nth-child(6){grid-area:network;text-align:right;font-size:12px}
  .alertsTable td:nth-child(6) .badge{padding:3px 8px}
  .logTable tr{grid-template-columns:.95fr 1.45fr auto;gap:7px 6px;padding:10px 12px}
  .logTable td,.logTable td:first-child,.logTable tr:last-child td:first-child{font-size:13px;grid-column:auto;border:0;padding:0}
  .logTable td:first-child::before{display:block}
  .logTable td::before{font-size:11px}
  .logTable td:nth-child(3){text-align:right}
  .logTable td[data-empty="true"]{display:none}
  .logTable td:nth-child(6){grid-column:auto}
  .logTable td:nth-child(6)::before{content:"Excluded"}
  @container (max-width:300px){
    .logTable tr{grid-template-columns:.95fr 1.5fr auto;padding:10px 8px}
    .logTable td{font-size:12px}
  }
}
@media(max-width:990px){
  header{position:sticky;top:0;z-index:2;padding-inline:12px;flex-wrap:nowrap!important}
  header .row{gap:4px}
  header .icon,.drawer .icon,.sceneControl button{width:auto;min-width:44px;min-height:44px}
  header .row:first-child>:is(b,small,svg),header .glyph{display:none}
  .mobileBrand{display:inline-flex;color:var(--ink);padding:0 3px;gap:7px;font-size:18px;background:transparent;font-weight:700;letter-spacing:-.6px;border:none;min-height:44px}
  .mobileBrand .logo{width:29px;height:31px;border-radius:9px;color:white;box-shadow:none}
  .navShade{display:block;position:fixed;inset:0;z-index:4;background:#10142a80;backdrop-filter:blur(3px)}
  aside.open{z-index:5;width:min(305px,91vw);box-shadow:4px 0 25px #11132e40;padding:16px 14px calc(20px + env(safe-area-inset-bottom))}
  aside .brand{padding:0 0 7px 10px;gap:9px}
  .closeNav{display:inline-flex;min-height:44px;width:44px;justify-content:center;margin-left:auto;padding:0}
  aside .caption{margin-top:14px}
  aside button{min-height:45px}
  body:has(aside.open){overflow:hidden}
  .drawer{width:min(100%,485px);padding:0 20px calc(26px + env(safe-area-inset-bottom));max-height:100dvh}
  .drawer>.line:first-child{position:sticky;top:0;z-index:2;margin:0 0 18px;background:var(--card);padding:10px 0}
  .drawer form label,.drawer form,.drawer .stack{min-width:0;grid-template-columns:minmax(0,1fr)}
  .drawer form button,.drawer input,.drawer select,.drawer .stack button{min-height:46px}
  .drawer form input,.drawer form select{width:100%;font-size:16px}
  .drawer .line{overflow-wrap:anywhere}
  .drawer .spread b{max-width:100%}
  .drawer .line>b{margin-left:auto}
  .space button{min-width:40px;min-height:40px}
  .space .row{gap:6px}
  .sceneControl button{width:44px;height:44px}
  .space .scene{touch-action:pan-y}
  .model{touch-action:pan-y}
}
@media(max-width:760px){
  .body{padding:16px 14px calc(30px + env(safe-area-inset-bottom))}
  .title{gap:14px;margin-bottom:17px}
  .title .actions,.welcome .actions{display:grid;grid-template-columns:1fr 1.08fr;gap:8px;width:100%}
  .actions button,.welcome .actions button{min-height:45px;padding:9px 5px;font-size:clamp(12px,3.45vw,14px);gap:5px;line-height:1.2}
  .welcome .actions button{font-size:clamp(12px,3.12vw,14px)}
  .panel button:not(.mono),.homeHeading button,.panel select,.panel input:not([type=checkbox]){min-height:42px}
  .stat .spread{flex-wrap:nowrap;gap:6px;align-items:center}
  .stat .spread small{line-height:1.3;font-size:12px}
  .stat .glyph{flex-shrink:0}
  .stat .sub{line-height:1.4}
  .panel .legend{gap:8px 13px}
  .panel select{max-width:100%}
  .panel .row.wrap.filters{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
  .row.wrap.filters>input,.row.wrap.filters>select:only-child{grid-column:1/-1}
  .row.wrap.filters>select,.row.wrap.filters input{width:100%;min-width:0}
  .row.wrap.filters label:has([type=checkbox]){grid-row:2;grid-column:2;display:flex;gap:8px;align-items:center;min-height:44px}
  .row.wrap.filters label input[type=checkbox]{width:19px;height:19px;accent-color:var(--purple)}
  .row.wrap.filters label:has([type=date]){display:grid;gap:4px;min-width:0;color:var(--dim);font-size:12px}
  .row.wrap.filters label input[type=date]{display:block;width:100%;min-width:0;max-width:100%;padding:8px 4px;font-size:14px;color:var(--ink);font-family:inherit}
  .row.wrap.filters>input,.row.wrap.filters>select{font-size:16px;padding-inline:10px}
  .spread.filters .row{flex:auto;justify-content:flex-end}
  .spread.filters button{padding:8px 11px}
  .stack{gap:14px}
  .panel .notice,.notice span{overflow-wrap:anywhere;min-width:0}
  .space .scene{min-height:200px;height:clamp(200px,58vw,305px)}
  .space.large .scene{min-height:225px}
  .panel .space small,.space small{font-size:12px}
  .homeHeading{margin:14px 0 9px}
}
@media(max-width:370px){
  .body{padding-inline:10px}
  .panel{padding:13px}
  .stat{padding:10px}
  .welcome .actions{grid-template-columns:1fr}
  .welcome .actions button{font-size:14px}
  .title .actions button{font-size:12px}
  .copy{padding:23px 16px 0}
  .welcome h1{font-size:38px}
  .eyebrow{letter-spacing:.65px}
  .num{font-size:22px}
  .space h2{font-size:15px}
  .drawer{padding-inline:15px}
  .drawer .num{display:flex;flex-wrap:wrap;gap:10px;align-items:center}
  .row.wrap.filters label input[type=date]{font-size:13px}
}
@media(max-width:345px){
  .panel .row.wrap.filters{grid-template-columns:minmax(0,1fr)}
  .row.wrap.filters label:has([type=checkbox]){grid-row:auto;grid-column:auto}
  .row.wrap.filters label input[type=date]{font-size:16px}
  .stat .glyph{display:none}
  .panel .spread{gap:7px}
  .title .actions{grid-template-columns:1fr}
  header{padding-inline:5px}
}
@media(max-height:540px) and (orientation:landscape){
  header{position:static}
  aside.open{padding-top:7px}
  .drawer>.line:first-child{padding:3px 0}
}
</style></head><body><div id="root"></div><script src="/app.js"></script></body></html>"""

jsx = r"""
import React, { useState as state, useEffect as effect, useRef } from "react";
import { createRoot } from "react-dom/client";
import {
  ShieldCheck,
  LayoutDashboard,
  ScanSearch,
  Network,
  ChartNoAxesCombined,
  FlaskConical,
  ServerCog,
  BookOpenCheck,
  Building2,
  Radio,
  ArrowRight,
  Plus,
  Minus,
  Play,
  Pause,
  Moon,
  Sun,
  Menu,
  X,
  ChevronRight,
  ChevronLeft,
  RotateCcw,
  ShieldAlert,
  LockKeyhole,
  TrendingUp,
  Waypoints,
  Bell,
  Maximize2,
  Check,
  Send,
} from "lucide-react";
import {
  ResponsiveContainer,
  AreaChart,
  Area,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  BarChart,
  Bar,
  LineChart,
  Line,
} from "recharts";
const pages = [
  ["Overview", LayoutDashboard],
  ["Alerts", ScanSearch],
  ["Fraud rings", Network],
  ["Performance", ChartNoAxesCombined],
  ["Privacy lab", FlaskConical],
  ["Network admin", ServerCog],
  ["Compliance", BookOpenCheck],
];
const pct = (x) => (x * 100).toFixed(2) + "%",
  num = (x) => x.toLocaleString("en-US"),
  pts = (x) => (x > 0 ? "+" : "") + (100 * x).toFixed(1) + " pp";
const colors = ["#7957ef", "#16bfab", "#fa7596", "#469aff"];
const api = async (path, data) => {
  let r = await fetch(
    "/api/" + path,
    data === undefined
      ? {}
      : {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(data),
        },
  );
  if (!r.ok) {
    let { detail } = await r.json().catch(()=>({detail:"Request failed ("+r.status+")"}));
    throw Error(typeof detail === "string" ? detail : detail?.[0]?.msg || "Request failed");
  }
  return r.json();
};
function Stat({ label, value, note, icon: Icon, tint = "" }) {
  return (
    <div className="panel stat">
      <div className="spread">
        <small>{label}</small>
        <span className={"glyph " + tint}>
          <Icon size={19} />
        </span>
      </div>
      <div className="num">{value}</div>
      <div className="sub">{note}</div>
    </div>
  );
}
function Chart({ rows, fields, type = "line", x = "round", percent = true }) {
  let C = type === "area" ? AreaChart : type === "bar" ? BarChart : LineChart;
  return (
    <>
      <div className="row legend wrap">
        {fields.map(([k, name], i) => (
          <span key={k}>
            <i style={{ background: colors[i] }} />
            {name}
          </span>
        ))}
      </div>
      <div className="chart">
        <ResponsiveContainer width="100%" height="100%">
          <C data={rows} margin={{ top: 8, right: 16, bottom: 0, left: 0 }}>
            <defs>
              {fields.map(([k], i) => (
                <linearGradient key={k} id={"shade" + k} x1="0" y1="0" x2="0" y2="1">
                  <stop offset="0%" stopColor={colors[i]} stopOpacity={0.36} />
                  <stop offset="100%" stopColor={colors[i]} stopOpacity={0.01} />
                </linearGradient>
              ))}
            </defs>
            <CartesianGrid stroke="var(--line)" vertical={false} strokeDasharray="4 4" />
            <XAxis
              dataKey={x}
              axisLine={false}
              tickLine={false}
              minTickGap={16}
              dy={6}
              tickFormatter={(v) => (x === "date" ? v.slice(5) : v)}
            />
            <YAxis
              width={53}
              axisLine={false}
              tickLine={false}
              tickFormatter={(v) => (percent ? Math.round(v * 100) + "%" : num(v))}
              domain={percent ? [0, 1] : [0, "auto"]}
            />
            <Tooltip
              formatter={(v) => (percent ? pct(v) : num(v))}
              cursor={{ stroke: "#a9a3e8", fill: "#9080fa12" }}
            />
            {fields.map(([k, name], i) => {
              let p = { dataKey: k, name, stroke: colors[i], isAnimationActive: false };
              return type === "area" ? (
                <Area
                  key={k}
                  {...p}
                  type="monotone"
                  strokeWidth={2.6}
                  fill={"url(#shade" + k + ")"}
                />
              ) : type === "bar" ? (
                <Bar key={k} {...p} fill={colors[i]} radius={[6, 6, 0, 0]} maxBarSize={35} />
              ) : (
                <Line key={k} {...p} type="monotone" strokeWidth={3} />
              );
            })}
          </C>
        </ResponsiveContainer>
      </div>
    </>
  );
}
function Ring({ d, select, selected, large = false }) {
  const [angle, rotate] = state([0.36, 0.18]),
    [zoom, scale] = state(1),
    drag = useRef(null);
  const rings = unique(d.rings).slice(0, 48);
  const names = d.banks.map((b) => b.name).filter((n) => rings.some((r) => n in r.banks));
  function project(x, y, z) {
    let [a, b] = angle,
      u = x * Math.cos(a) - z * Math.sin(a),
      v = x * Math.sin(a) + z * Math.cos(a);
    let depth = v * Math.cos(b) + y * Math.sin(b),
      s = 380 / (420 - depth);
    return { x: 200 + u * s * zoom, y: 119 + (y * Math.cos(b) - v * Math.sin(b)) * s * zoom, s };
  }
  const nodes = rings.map((r, i) => {
    let a = i * 2.39996,
      y = 1 - (2 * (i + 0.5)) / rings.length,
      k = Math.sqrt(1 - y * y);
    return { ...project(142 * k * Math.cos(a), 101 * y, 109 * k * Math.sin(a)), r };
  });
  const banks = names.map((n, i) => ({
    n,
    x: 200 + 134 * Math.sin((i * 2 * Math.PI) / names.length),
    y: 119 - 79 * Math.cos((i * 2 * Math.PI) / names.length),
  }));
  return (
    <section className={"panel space " + (large ? "large" : "")}>
      <div className="spread">
        <h2>Fraud ring network</h2>
        <div className="row">
          {large ? (
            <>
              <button aria-label="Zoom out" onClick={() => scale(Math.max(0.6, zoom - 0.15))}>
                <Minus size={14} />
              </button>
              <button aria-label="Zoom in" onClick={() => scale(Math.min(1.8, zoom + 0.15))}>
                <Plus size={14} />
              </button>
            </>
          ) : (
            <button aria-label="Explore network" onClick={() => select(rings[0])}>
              <Maximize2 size={15} />
            </button>
          )}
        </div>
      </div>
      <svg
        className="scene"
        viewBox="0 0 400 238"
        onPointerDown={(e) => {
          drag.current = [e.clientX, e.clientY, ...angle];
        }}
        onPointerMove={(e) => {
          if (!drag.current || !e.buttons) return;
          let [x, y, a, b] = drag.current;
          rotate([a + 0.012 * (e.clientX - x), b + 0.012 * (e.clientY - y)]);
        }}
        onPointerUp={() => (drag.current = null)}
        onPointerCancel={() => (drag.current = null)}
      >
        <defs>
          <radialGradient id="orb" cx=".32" cy=".2" r=".8">
            <stop stopColor="#edeaff" />
            <stop offset=".34" stopColor="#ae98ff" />
            <stop offset="1" stopColor="#6541e9" />
          </radialGradient>
          <filter id="glow" x="-150%" y="-150%" width="400%" height="400%">
            <feGaussianBlur stdDeviation="5" />
          </filter>
        </defs>
        {[0, 32, 65, 100, 142].map((t) => (
          <ellipse
            key={t}
            cx="200"
            cy="119"
            rx="127"
            ry="54"
            transform={"rotate(" + t + " 200 119)"}
            stroke="#bdb6ff"
            opacity=".14"
            fill="none"
            strokeDasharray="3 4"
          />
        ))}
        {nodes.map(({ x, y, r }, i) =>
          banks
            .filter((b) => b.n in r.banks)
            .map((b) => (
              <path
                key={b.n + i}
                d={
                  "M" +
                  x +
                  " " +
                  y +
                  " Q" +
                  (x + b.x) / 2 +
                  " " +
                  ((y + b.y) / 2 - 13) +
                  " " +
                  b.x +
                  " " +
                  b.y
                }
                fill="none"
                stroke={r === selected ? "#6ffff1" : "#aa96ff"}
                strokeWidth={r === selected ? 2 : 0.95}
                opacity={r === selected ? 0.94 : 0.43}
              />
            )),
        )}
        {nodes
          .sort((a, b) => a.s - b.s)
          .map(({ x, y, s, r }, i) => (
            <g
              key={i}
              transform={"translate(" + x + " " + y + ")"}
              role="button"
              aria-label={"Inspect " + r.token.slice(0, 8)}
              tabIndex="0"
              onKeyDown={(e) => e.key === "Enter" && select(r)}
              onClick={() => select(r)}
            >
              <circle r={11 * s} fill="#a27bff" filter="url(#glow)" />
              <circle r={8 * s} fill={r === selected ? "#42ebd5" : "url(#orb)"} stroke="#d5c5ff" />
              <title>
                {r.token.slice(0, 12)} · {Object.keys(r.banks).length} banks
              </title>
            </g>
          ))}
        {banks.map(({ x, y, n }) => (
          <g key={n} transform={"translate(" + x + " " + y + ")"}>
            <circle r="24" fill="#774eff" filter="url(#glow)" />
            <circle r="20" stroke="#c9bfff" fill="#6846e6" />
            <Building2 x="-11" y="-11" size="22" />
            <text y="36" textAnchor="middle" fontSize="13" fontWeight="600" fill="white">
              {n}
            </text>
          </g>
        ))}
      </svg>
      <div className="spread">
        <small>{rings.length} receivers · Drag to rotate</small>
        {large ? (
          <button
            onClick={() => {
              rotate([0.36, 0.18]);
              scale(1);
            }}
          >
            <RotateCcw size={14} />
          </button>
        ) : (
          <button onClick={() => select(rings[0])}>
            Explore <ArrowRight size={14} />
          </button>
        )}
      </div>
    </section>
  );
}
function Table({ head, children, variant = "" }) {
  return (
    <div className="scroll">
      <table className={variant}>
        <thead>
          <tr>
            {head.map((h) => (
              <th key={h}>{h}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {React.Children.map(children, row => React.isValidElement(row) ?
            React.cloneElement(row, {}, React.Children.map(row.props.children, (cell,i) =>
              React.isValidElement(cell) ? React.cloneElement(cell, {"data-label":head[i],"data-empty":cell.props.children==="–"}) : cell
            )) : row)}
        </tbody>
      </table>
    </div>
  );
}
function Alerts({ rows, open, d }) {
  return (
    <>
      <Table
        variant="alertsTable" head={["Transaction", "Institution", "Type", "Simulation date", "Risk score", "Network", ""]}
      >
        {rows.map((r) => (
          <tr className="click" style={{"--risk-color":r.score > 0.9 ? "#ef5480" : "#f4b34c"}} key={r.id} onClick={() => open(r)}>
            <td>
              <button className="link mono">{r.id}</button>
            </td>
            <td>{r.bank}</td>
            <td>{r.kind}</td>
            <td>{r.date}</td>
            <td>
              <div className="row">
                <div className="bar">
                  <div
                    style={{ width: pct(r.score), background: r.score > 0.9 ? "#ef5480" : "#f4b34c" }}
                  />
                </div>
                <b>{pct(r.score)}</b>
              </div>
            </td>
            <td>
              {d.confirmed[r.token] ? (
                <span className="badge">Confirmed</span>
              ) : r.banks.length > 1 ? (
                <span className="badge purple">
                  <Waypoints size={14} />
                  {r.banks.length} banks
                </span>
              ) : (
                "Single bank"
              )}
            </td>
            <td>
              <ChevronRight size={16} />
            </td>
          </tr>
        ))}
      </Table>
      {!rows.length && <p className="sub">No matching alerts.</p>}
    </>
  );
}
function Overview({ d, go, open, ring }) {
  let [range, set] = state(30),
    m = d.runs[d.chosen],
    gain = m.recall - d.banks.slice(0, 3).reduce((a, b) => a + b.local.recall, 0) / 3;
  return (
    <div className="stack">
      <div className="stats">
        <Stat
          label="Banks connected"
          value={d.banks.length}
          note={m.rounds.length + " rounds completed"}
          icon={Building2}
          tint="purple"
        />
        <Stat
          label="Flagged transactions"
          value={num(d.count)}
          note={num(d.rings.length) + " cross-bank matches"}
          icon={ShieldAlert}
          tint="red"
        />
        <Stat
          label="Fraud recall"
          value={pct(m.recall)}
          note={pts(gain) + " vs. training banks"}
          icon={TrendingUp}
        />
        <Stat
          label="Privacy risk"
          value={
            <>
              {m.risk.toFixed(2)}
              <small> / 100</small>
            </>
          }
          note={pct(m.attack) + " attack accuracy"}
          icon={LockKeyhole}
          tint="blue"
        />
      </div>
      <div className="grid">
        <section className="panel">
          <div className="spread">
            <h2>Alert activity</h2>
            <select aria-label="Chart range" value={range} onChange={(e) => set(+e.target.value)}>
              {[7, 14, 30].map((v) => (
                <option key={v} value={v}>
                  Last {v} days
                </option>
              ))}
            </select>
          </div>
          <Chart
            rows={d.series.slice(-range)}
            fields={[
              ["alerts", "All alerts"],
              ["critical", "Risk ≥ 90%"],
              ["linked", "Cross-bank"],
            ]}
            percent={false}
            type="area"
            x="date"
          />
        </section>
        <Ring d={d} select={ring} />
      </div>
      <section className="panel">
        <div className="spread">
          <h2>Highest risk alerts</h2>
          <button className="link" onClick={() => go(1)}>
            View all alerts <ArrowRight size={15} />
          </button>
        </div>
        <Alerts rows={d.top} open={open} d={d} />
      </section>
    </div>
  );
}
function List({ d, open, filter, log = false }) {
  const [f, set] = state({ q: filter || "", offset: 0 }),
    [rows, show] = state({ items: [], count: 0 });
  const update = (o) => set({ ...f, offset: 0, ...o }),
    size = log ? 20 : 12;
  effect(() => {
    let active = true;
    api((log ? "log" : "alerts") + "?" + new URLSearchParams(f)).then((r) => {
      if (active) show(r);
    });
    return () => (active = false);
  }, [JSON.stringify(f), d.count, d.logs, d.seconds]);
  return (
    <section className="panel">
      <div className="spread">
        <h2>
          {log ? "Transfer log" : "Ranked alerts"} · {num(rows.count)}
        </h2>
        {!log && <button onClick={() => set({ offset: 0, q: "" })}>Clear filters</button>}
      </div>
      <div className="row wrap filters">
        {log ? (
          <select onChange={(e) => update({ kind: e.target.value })}>
            <option value="">All messages</option>
            {["masked update", "fingerprint", "broadcast"].map((k) => (
              <option key={k}>{k}</option>
            ))}
          </select>
        ) : (
          <>
            <input
              aria-label="Find alerts" placeholder="ID, fingerprint or type"
              value={f.q}
              onChange={(e) => update({ q: e.target.value })}
            />
            <select aria-label="Filter by bank" value={f.bank || ""} onChange={(e) => update({ bank: e.target.value })}>
              <option value="">All banks</option>
              {d.banks.map((b) => (
                <option key={b.name}>{b.name}</option>
              ))}
            </select>
            {["start", "end"].map((k) => (
              <label key={k}>
                {k === "start" ? "From" : "To"}{" "}
                <input
                  type="date"
                  value={f[k] || ""}
                  onChange={(e) => update({ [k]: e.target.value })}
                />
              </label>
            ))}
            <label>
              <input
                type="checkbox"
                checked={!!f.linked}
                onChange={(e) => update({ linked: e.target.checked })}
              />{" "}
              Cross-bank
            </label>
          </>
        )}
      </div>
      {log ? (
        <Table variant="logTable" head={["Sender", "Message", "Payload", "Round", "Noise σ", "Excluded bank"]}>
          {rows.items.map((r, i) => (
            <tr key={i}>
              <td>{r.bank}</td>
              <td>{r.kind}</td>
              <td>{r.size} B</td>
              <td>{r.round || "–"}</td>
              <td>{r.sigma ?? "–"}</td>
              <td>{r.without || "–"}</td>
            </tr>
          ))}
        </Table>
      ) : (
        <Alerts rows={rows.items} d={d} open={open} />
      )}
      <div className="spread filters">
        <small>
          {rows.count ? f.offset + 1 : 0}–{f.offset + rows.items.length} of {num(rows.count)}
        </small>
        <div className="row">
          <button disabled={f.offset === 0} onClick={() => update({ offset: f.offset - size })}>
            <ChevronLeft size={16} />
            Previous
          </button>
          <button
            disabled={f.offset + size >= rows.count}
            onClick={() => update({ offset: f.offset + size })}
          >
            Next
            <ChevronRight size={16} />
          </button>
        </div>
      </div>
    </section>
  );
}
function unique(rows) {
  return [...new Map([...rows].reverse().map((r) => [r.token, r])).values()].reverse();
}
function Rings({ d, target, search }) {
  const rings = unique(d.rings),
    [key, choose] = state(target?.token);
  const r = rings.find((t) => t.token === key) || rings[0];
  if (!r) return <div className="panel">No cross-bank matches yet.</div>;
  const first = Object.entries(r.banks).sort((a, b) => a[1] - b[1]);
  return (
    <div className="stack">
      <div className="grid">
        <Ring d={d} selected={r} select={(item) => choose(item.token)} large />
        <section className="panel">
          <h2>Pattern timeline</h2>
          <p className="sub">First report per bank in the latest matched six-hour window.</p>
          <select
            style={{ margin: "18px 0", width: "100%" }}
            value={r.token}
            onChange={(e) => choose(e.target.value)}
          >
            {rings.map((t) => (
              <option key={t.token} value={t.token}>
                {t.token.slice(0, 12)} · {Object.keys(t.banks).length} banks
              </option>
            ))}
          </select>
          {first.map(([b, h], i) => (
            <div className="row line" key={b}>
              <span className="glyph purple">
                <Building2 size={17} />
              </span>
              <div>
                <b>
                  {b} · Hour {h}
                </b>
                <div className="sub">
                  {["First report", "Network warning possible"][i] || "Further sighting"} · +
                  {h - first[0][1]}h
                </div>
              </div>
            </div>
          ))}
          <button className="primary" onClick={() => search(r.token)}>
            Inspect related alerts <ArrowRight size={16} />
          </button>
        </section>
      </div>
      <div className="panel">
        <h2>Detection coverage</h2>
        <p className="sub">
          {d.detected} of {d.planted} planted receivers recovered · {rings.length} unique receivers
          across {d.rings.length} matching windows. The graph shows up to 48 recent receivers. Use the
          selector for the complete list.
        </p>
      </div>
    </div>
  );
}
function Performance({ d }) {
  let m = d.runs[d.chosen],
    delta = d.banks.at(-1),
    [joined, set] = state(false);
  let rows = d.banks.map((b) => ({ name: b.name, local: b.local.recall, global: m.recall }));
  return (
    <div className="stack">
      <div className="grid equal">
        <section className="panel">
          <h2>Recall by institution</h2>
          <Chart
            type="bar"
            x="name"
            rows={rows}
            fields={[
              ["local", "Stand-alone"],
              ["global", "Federated"],
            ]}
          />
        </section>
        <section className="panel">
          <h2>Training rounds</h2>
          <Chart
            rows={m.rounds}
            fields={[
              ["recall", "Recall"],
              ["precision", "Precision"],
              ["f1", "F1"],
            ]}
          />
        </section>
      </div>
      <section className="panel">
        <h2>Shared test set · {num(d.test)} transactions</h2>
        <p className="sub">
          {num(d.fraud)} fraud cases. All models use the same test set and a 0.5 threshold. The
          comparison excludes network boosts.
        </p>
        <Table
          head={["Model", "Recall", "Precision", "F1", "PR-AUC (AP)", "Accuracy", "Recall gain"]}
        >
          {[...d.banks.map((b) => ({ name: b.name, ...b.local })), { name: "Federated", ...m }].map(
            (b) => (
              <tr key={b.name}>
                <td>
                  <b>{b.name}</b>
                </td>
                {["recall", "precision", "f1", "pr_auc", "accuracy"].map((k) => (
                  <td key={k}>{pct(b[k])}</td>
                ))}
                <td>{b.name === "Federated" ? "–" : pts(m.recall - b.recall)}</td>
              </tr>
            ),
          )}
        </Table>
      </section>
      <section className="panel spread">
        <div>
          <h2>Delta cold start</h2>
          <p className="sub">
            {delta.count} training rows · {delta.fraud} fraud cases · Delta did not contribute updates
          </p>
          <div className="num">
            {pct(joined ? m.recall : delta.local.recall)}{" "}
            <small>recall {joined ? "with shared model" : "alone"}</small>
          </div>
        </div>
        <button className="primary" onClick={() => set(!joined)}>
          {joined ? "Show stand-alone" : "Join network demo"}
        </button>
      </section>
    </div>
  );
}
function Privacy({ d }) {
  let [i, set] = state(d.chosen),
    m = d.runs[i];
  return (
    <div className="stack">
      <div className="grid">
        <section className="panel">
          <h2>Detection and privacy trade-off</h2>
          <Chart
            rows={d.runs}
            x="sigma"
            fields={[
              ["recall", "Recall"],
              ["precision", "Precision"],
              ["attack", "Attack accuracy"],
            ]}
          />
          <small>Gaussian noise multiplier σ</small>
        </section>
        <section className="panel">
          <div className="spread">
            <h2>Noise level · σ {m.sigma}</h2>
            <button className="link" onClick={() => set(d.chosen)}>
              Recommended
            </button>
          </div>
          <input
            aria-label="Noise level"
            type="range"
            min="0"
            max={d.runs.length - 1}
            value={i}
            onChange={(e) => set(+e.target.value)}
          />
          <div className="spread">
            {d.runs.map((r) => (
              <small key={r.sigma}>{r.sigma}</small>
            ))}
          </div>
          <div className="num">
            {m.risk.toFixed(2)} <small>/ 100 privacy risk</small>
          </div>
          <div className="bar" style={{ width: "100%", height: 9 }}>
            <div style={{ background: "var(--mint)", width: m.risk + "%" }} />
          </div>
          <div className="line spread">
            Fraud recall <b>{pct(m.recall)}</b>
          </div>
          <div className="line spread">
            Membership attack <b>{pct(m.attack)}</b>
          </div>
          <small>
            The slider previews measured runs. Scoring stays on σ {d.runs[d.chosen].sigma}, selected
            for validation F1 among nonzero levels with attack accuracy ≤ 60%.
          </small>
        </section>
      </div>
      <div className="panel">
        <h2>Privacy experiments</h2>
        <Table
          head={["Noise σ", "Recall", "Precision", "Attack accuracy", "Risk / 100", "Validation F1"]}
        >
          {d.runs.map((r, j) => (
            <tr key={j} className="click" onClick={() => set(j)}>
              <td>
                {r.sigma} {i === j && <Check size={15} />}
              </td>
              <td>{pct(r.recall)}</td>
              <td>{pct(r.precision)}</td>
              <td>{pct(r.attack)}</td>
              <td>{r.risk.toFixed(3)}</td>
              <td>{pct(r.validation)}</td>
            </tr>
          ))}
        </Table>
        <p className="sub">
          Confidence attack with {num(m.samples)} members and an equal number of nonmembers, split
          between calibration and evaluation. Risk is twice the percentage points above chance,
          floored at zero. This experiment provides no formal differential privacy guarantee.
        </p>
      </div>
    </div>
  );
}
function Admin({ d, s, post }) {
  let [checks, set] = state([]);
  return (
    <div className="stack">
      <section className="panel">
        <div className="spread">
          <h2>Institution status</h2>
          <button
            disabled={s.busy}
            className="primary"
            onClick={() =>
              confirm("Retraining resets session alerts and broadcasts. Continue?") && post("train")
            }
          >
            <RotateCcw size={15} />
            Retrain models
          </button>
        </div>
        {s.hosted&&<p className="sub">Retrain a private session model on rounded PaySim features. Historical alerts and the original privacy sweep stay available.</p>}
        {s.training&&<Chart rows={s.training.rounds} fields={[["recall","Session recall"],["precision","Session precision"]]}/>}
        <Table
          head={["Bank", "Role", "Private rows", "Fraud rate", "Fraud mix", "Recall contribution"]}
        >
          {d.banks.map((b) => (
            <tr key={b.name}>
              <td>{b.name}</td>
              <td>
                <span className="badge">
                  {b.contribution == null ? "Cold start" : "Training member"}
                </span>
              </td>
              <td>{num(b.count)}</td>
              <td>{pct(b.fraud / b.count)}</td>
              <td>
                {Object.entries(b.mix)
                  .map(([k, v]) => k + " " + num(v))
                  .join(" · ") || "None"}
              </td>
              <td>{b.contribution == null ? "–" : pts(b.contribution)}</td>
            </tr>
          ))}
        </Table>
        <p className="sub">
          Contribution compares network recall with a separate run omitting that bank. Last training
          took {d.seconds}s.
        </p>
      </section>
      <div className="grid equal">
        <section className="panel">
          <h2>Update integrity</h2>
          <p className="sub">
            An isolated simulation injects an extreme shift into one model update. Individual
            distances are unavailable during masked aggregation.
          </p>
          <button className="filters" onClick={async () => set((await post("poison")) || [])}>
            Simulate poisoned update
          </button>
          {checks.map((c) => (
            <div key={c.bank} className="spread line">
              {c.bank} · distance {c.distance.toFixed(1)}
              <span className={"badge " + (c.rejected ? "red" : "")}>
                {c.rejected ? "Rejected" : "Accepted"}
              </span>
            </div>
          ))}
        </section>
        <section className="panel">
          <h2>Model monitoring</h2>
          <div className="line">
            <b>{d.drift.alert ? "Drift warning · retrain" : "No recall drift above 5 pp"}</b>
            <p className="sub">
              {pct(d.drift.early)} → {pct(d.drift.late)} across test hour {d.drift.split}
            </p>
          </div>
          <h3>False positive rates by balance</h3>
          {d.groups.map((g) => (
            <div className="spread line" key={g.group}>
              {g.group}
              <b>{pct(g.fpr)}</b>
            </div>
          ))}
          <small>Balance groups are proxies. PaySim supplies no demographic attributes.</small>
        </section>
      </div>
      <div className="notice">
        {num(d.logs)} accepted messages · {num(d.bytes)} payload bytes · {d.raw} raw rows transmitted
      </div>
      <List d={d} log />
    </div>
  );
}
function Compliance() {
  return (
    <section className="panel detail">
      <h2>Privacy principles and controls</h2>
      <p className="sub">
        Design review for a local simulation. This is not a certification of compliance.
      </p>
      {[
        [
          "Purpose and minimisation",
          "The coordinator only accepts fixed-size masked updates and keyed fingerprints with simulation hours. Local scoring uses synthetic payment details.",
        ],
        [
          "Safeguards",
          "Pairwise masks cancel in the aggregate. Banks clip and perturb updates. A shared HMAC key allows matching. Single-process isolation cannot protect against a malicious host or key holder.",
        ],
        [
          "Accountability",
          "Inspect payload sizes, update rounds and message types in Network admin. Administrative diagnostics share a local host with the simulated banks.",
        ],
        [
          "Retention and rights",
          "Live sessions reset on restart or retraining. Training artifacts remain on disk. Production use would require retention policies, access controls, rights handling and incident response.",
        ],
      ].map(([k, t]) => (
        <div className="line" key={k}>
          <h3>{k}</h3>
          <p>{t}</p>
        </div>
      ))}
      <a
        href="https://www.indiacode.nic.in/bitstream/123456789/22037/1/a2023-22.pdf"
        target="_blank"
        rel="noreferrer"
      >
        Reference · India’s Digital Personal Data Protection Act, 2023
      </a>
    </section>
  );
}

function Drawer({ d, item, close, open, post, ring, error }) {
  let r = item,
    confirmed = d.confirmed[r.token];
  effect(() => {
    const fn = (e) => e.key === "Escape" && close();
    window.addEventListener("keydown", fn);
    return () => window.removeEventListener("keydown", fn);
  }, []);
  return (
    <div className="backdrop" onClick={close}>
      <section
        role="dialog"
        aria-modal="true"
        className="drawer"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="spread line">
          <h2>
            {r === "new"
              ? "Score a transaction"
              : r === "news"
                ? "Network broadcasts"
                : "Transaction details"}
          </h2>
          <button aria-label="Close" className="icon" onClick={close}>
            <X />
          </button>
        </div>
        {error && <p className="notice error">{error}</p>}
        {r === "new" ? (
          <form
            className="stack"
            onSubmit={async (e) => {
              e.preventDefault();
              let result = await post("score", Object.fromEntries(new FormData(e.currentTarget)));
              if (result) open(result);
            }}
          >
            <p className="sub">
              Use simulated values only. Submit the same receiver at another bank to test cross-bank
              matching.
            </p>
            <label>
              Institution
              <select name="bank">
                {d.banks.map((b) => (
                  <option key={b.name}>{b.name}</option>
                ))}
              </select>
            </label>
            <label>
              Transaction type
              <select name="type">
                {["TRANSFER", "CASH_OUT", "PAYMENT", "DEBIT", "CASH_IN"].map((t) => (
                  <option key={t}>{t}</option>
                ))}
              </select>
            </label>
            <label>
              Receiver alias
              <input name="nameDest" required maxLength={100} />
            </label>
            {[
              ["amount", "Amount"],
              ["oldbalanceOrg", "Opening balance"],
              ["newbalanceOrig", "Closing balance"],
            ].map(([k, l]) => (
              <label key={k}>
                {l}
                <input
                  name={k}
                  type="number"
                  min={k === "amount" ? 0.01 : 0}
                  max={1e12}
                  step=".01"
                  required
                />
              </label>
            ))}
            <button className="primary">Calculate risk</button>
          </form>
        ) : r === "news" ? (
          <>
            {!Object.keys(d.confirmed).length && <small>No alerts confirmed this session.</small>}
            {Object.entries(d.confirmed).map(([token, v]) => (
              <div className="line" key={token}>
                <b>
                  {v.source} · {token.slice(0, 12)}
                </b>
                <p>Sent to {v.recipients.join(", ")}</p>
                <small>{new Date(v.at).toLocaleString()}</small>
              </div>
            ))}
          </>
        ) : (
          <>
            <h2>
              {r.id} · {r.bank}
            </h2>
            <p className="sub">
              {r.kind} · {r.date} · {r.timestamp ? "Live session" : "Simulation hour " + r.hour}
            </p>
            <div className="num">
              {pct(r.score)}{" "}
              <span className={"badge " + (r.score >= 0.5 ? "red" : "")}>
                {r.score >= 0.5 ? "Flagged" : "Below threshold"}
              </span>
            </div>
            {[
              ["Bank alone", r.alone],
              ["Global model", r.base],
              ["With network", r.score],
            ].map(([k, v]) => (
              <div key={k} className="spread line">
                {k}
                <b>{pct(v)}</b>
              </div>
            ))}
            <h3>Score explanation</h3>
            <small>
              Largest signed model contributions in log-odds. Network boost shown in probability
              points.
            </small>
            {r.reasons.map(([k, v], i) => (
              <div key={k} className="spread line">
                {k}
                <b>{i === 3 ? pts(v) : (v > 0 ? "+" : "") + v.toFixed(3)}</b>
              </div>
            ))}
            {r.token && (
              <div className="stack">
                <div className="boxed">
                  <span className="mono">{r.token.slice(0, 16)}…</span>
                  <div className="sub">Reports at scoring time · {r.banks.join(", ")}</div>
                </div>
                {d.rings.some((t) => t.token === r.token) && (
                  <button onClick={() => ring(d.rings.find((t) => t.token === r.token))}>
                    View pattern timeline
                  </button>
                )}
                {confirmed ? (
                  <div className="notice">Broadcast to {confirmed.recipients.join(", ")}</div>
                ) : (
                  <button className="primary" onClick={() => post("confirm/" + r.id)}>
                    <Send size={16} />
                    Confirm and broadcast
                  </button>
                )}
              </div>
            )}
          </>
        )}
      </section>
    </div>
  );
}
import * as T from "three";
import { House, Rotate3d, ArrowUpRight, ScanLine, Fingerprint } from "lucide-react";
const HOME = pages.length;
const routes = [...pages.map(([name]) => name.toLowerCase().replaceAll(" ", "-")), "home"];
function currentPage() {
  const index = routes.indexOf(location.hash.slice(1));
  return index === -1 ? HOME : index;
}
function Preview({ section, d }) {
  if (section === 1) {
    const counts = d.series.slice(-21).map((day) => day.alerts);
    const max = Math.max(...counts),
      min = Math.min(...counts);
    const line = counts.map((v, i) => [
      3 + (i * 142) / Math.max(1, counts.length - 1),
      53 - ((v - min) * 39) / Math.max(1, max - min),
    ]);
    const path = line.map(([x, y], i) => (i ? "L" + x + " " + y : "M" + x + " " + y)).join(" ");
    return (
      <svg viewBox="0 0 150 70">
        <defs>
          <linearGradient id="spark" x2="0" y2="1">
            <stop stopColor="currentColor" stopOpacity=".35" />
            <stop offset="100%" stopColor="currentColor" stopOpacity="0" />
          </linearGradient>
        </defs>
        <path d={path + " L145 70 H3 Z"} fill="url(#spark)" />
        <path d={path} fill="none" stroke="currentColor" strokeLinejoin="round" strokeWidth="2.6" />
        <circle cx="145" cy={line.at(-1)[1]} r="4" fill="currentColor" />
      </svg>
    );
  }
  if (section === 2) {
    const nodes = unique(d.rings)
      .slice(0, 10)
      .map((r, i) => [70 + Math.cos(i * 0.628) * 53, 36 + Math.sin(i * 0.628) * 29, r]);
    return (
      <svg viewBox="0 0 145 74">
        {nodes.map(([x, y, r], i) => (
          <g key={i}>
            <path
              d={"M" + x + " " + y + " L70 36 " + nodes[(i + 3) % nodes.length].slice(0, 2).join(" ")}
              stroke="currentColor"
              strokeWidth="1.4"
              opacity=".33"
              fill="none"
            />
            <circle cx={x} cy={y} r={Object.keys(r.banks).length * 1.9} fill="currentColor" />
          </g>
        ))}
        <circle cx="70" cy="36" r="14" fill="currentColor" opacity=".15" />
        <circle cx="70" cy="36" r="8" fill="currentColor" />
      </svg>
    );
  }
  return (
    <svg viewBox="0 0 145 74">
      {d.runs.map((run, i) => {
        const h = run.f1 * 58,
          w = 96 / d.runs.length;
        return (
          <rect
            key={i}
            x={25 + w * i}
            y={66 - h}
            width={w * 0.65}
            height={h}
            rx="3"
            opacity={i === d.chosen ? 1 : 0.42}
            fill="currentColor"
          >
            <title>
              σ {run.sigma} · F1 {pct(run.f1)}
            </title>
          </rect>
        );
      })}
    </svg>
  );
}
function HomeScreen({ d, s, go, post, open }) {
  const m = d.runs[d.chosen];
  const shortcuts = [
    [1, ScanSearch, "Investigate alerts", num(d.count), "flagged transactions", "coral"],
    [2, Waypoints, "Explore fraud rings", num(unique(d.rings).length), "shared receivers", "iris"],
    [4, Fingerprint, "Privacy lab", m.risk.toFixed(2), "risk score out of 100", "aqua"],
  ];
  return (
    <div className="homePage">
      <section className="welcome">
        <div className="copy">
          <div className="eyebrow">
            <span className="pulse" />
            Collaborative fraud intelligence
          </div>
          <h1>
            Catch fraud
            <br />
            <span>across banks.</span>
          </h1>
          <p>
            PrismWatch connects {d.banks.length} simulated banks to spot shared fraud patterns. Each
            bank trains locally and keeps its transaction records private.
          </p>
          <div className="actions">
            <button className="start" onClick={() => go(0)}>
              Open dashboard <ArrowRight size={17} />
            </button>
            <button className="ghost" disabled={s.busy} onClick={() => open("new")}>
              <ScanLine size={17} /> Score transaction
            </button>
          </div>
        </div>
        <ShieldScene go={go} />
      </section>
      <div className="spread homeHeading">
        <h2>Quick access</h2>
        <button className="link" disabled={s.busy} onClick={() => post("replay/" + !s.playing)}>
          {s.playing ? <Pause size={15} /> : <Play size={15} />}
          {s.playing ? "Pause replay" : "Replay PaySim"}
        </button>
      </div>
      <div className="launchers">
        {shortcuts.map(([section, Icon, label, stat, hint, tone]) => (
          <button
            key={section}
            className={"jump " + tone}
            aria-label={label}
            onClick={() => go(section)}
          >
            <div className="spread">
              <span className="row">
                <span className="mark">
                  <Icon size={19} />
                </span>
                <strong>{label}</strong>
              </span>
              <ArrowUpRight className="jumpArrow" size={17} />
            </div>
            <div className="spread readings">
              <span>
                <b>{stat}</b>
                <small>{hint}</small>
              </span>
              <span aria-hidden="true" className="spark">
                <Preview d={d} section={section} />
              </span>
            </div>
          </button>
        ))}
      </div>
      <div className="more">
        {[
          [3, "Model performance", pct(m.recall) + " recall"],
          [5, "Network admin", m.rounds.length + " rounds"],
          [6, "Compliance", "Privacy controls"],
        ].map(([i, title, hint]) => {
          const Icon = pages[i][1];
          return (
            <button key={i} onClick={() => go(i)}>
              <Icon size={19} />
              <span>
                {title}
                <small>{hint}</small>
              </span>
              <ChevronRight size={16} />
            </button>
          );
        })}
      </div>
    </div>
  );
}
// Build the studio lighting locally. No external textures or network calls.
// Build the studio lighting locally. No external textures or network calls.
function studio(THREE) {
  const w = 256,
    h = 128,
    pixels = new Float32Array(w * h * 4);
  for (let j = 0; j < h; j++) {
    const y = Math.sin((j / h - 0.5) * Math.PI);
    for (let i = 0; i < w; i++) {
      let a = (i / w) * 2 * Math.PI,
        x = Math.cos(a),
        z = Math.sin(a),
        idx = (j * w + i) * 4;
      let soft = 0.18 + 0.7 * Math.max(0, y);
      let strip = Math.abs(x - 0.36 * y) < 0.09 && y > -0.5 ? 5 : 0;
      let rim = Math.abs(y + 0.36) < 0.055 ? 3 : 0;
      let key = (x < -0.32 && x > -0.8 && y > 0.2 ? 3.2 : 0) + strip + rim;
      pixels.set([soft * 0.8 + key, soft * 0.85 + key, soft * 1.9 + key + (z < 0 ? 1.3 : 0), 1], idx);
    }
  }
  const texture = new THREE.DataTexture(pixels, w, h, THREE.RGBAFormat, THREE.FloatType);
  texture.mapping = THREE.EquirectangularReflectionMapping;
  texture.needsUpdate = true;
  return texture;
}

function buildShield(host, paused, loaded) {
  const canvas = document.createElement("canvas");
  const gl = canvas.getContext("webgl2", { antialias: true, alpha: true });
  if (!gl) return;
  const renderer = new T.WebGLRenderer({ canvas, context: gl, alpha: true, antialias: true });
  renderer.setPixelRatio(Math.min(1.65, window.devicePixelRatio));
  renderer.toneMapping = T.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.14;
  const scene = new T.Scene(),
    camera = new T.PerspectiveCamera(34, 1, 0.1, 50);
  const env = studio(T);
  scene.environment = env;
  scene.environmentIntensity = 0.72;
  const shield = new T.Group();
  scene.add(shield);
  const metal = (color, m = 0.8, r = 0.2, light = 0x000000) =>
    new T.MeshStandardMaterial({ color, metalness: m, roughness: r, emissive: light });
  const violet = metal(0x5038f6, 0.6, 0.18, 0x160456);
  const edge = metal(0xc7c3ff, 0.94, 0.16);
  const silver = metal(0xffffff, 0.48, 0.13, 0x555577);
  const ink = metal(0x1a1066, 0.85, 0.18);
  const glow = new T.MeshBasicMaterial({ color: 0xb8a1ff, toneMapped: false });
  function mesh(parent, geometry, material, x = 0, y = 0, z = 0) {
    const obj = new T.Mesh(geometry, material);
    obj.position.set(x, y, z);
    parent.add(obj);
    return obj;
  }
  // Each shell is a curved, beveled extrusion. The front bows out toward the camera.
  const boundary = new T.Shape();
  boundary.moveTo(0, 1.46);
  boundary.bezierCurveTo(0.48, 1.21, 0.88, 1.08, 1.26, 1.01);
  boundary.lineTo(1.26, 0.24);
  boundary.bezierCurveTo(1.26, -0.55, 0.82, -1.15, 0, -1.55);
  boundary.bezierCurveTo(-0.82, -1.15, -1.26, -0.55, -1.26, 0.24);
  boundary.lineTo(-1.26, 1.01);
  boundary.bezierCurveTo(-0.88, 1.08, -0.48, 1.21, 0, 1.46);
  function layer(path, scale, z, depth, bevel, material) {
    const g = new T.ExtrudeGeometry(path, {
      depth,
      bevelEnabled: true,
      bevelThickness: bevel,
      bevelSize: bevel,
      bevelSegments: 5,
      curveSegments: 22,
    });
    g.scale(scale, scale, 1);
    const pos = g.attributes.position;
    for (let i = 0; i < pos.count; i++) {
      const x = pos.getX(i),
        y = pos.getY(i);
      pos.setZ(i, pos.getZ(i) - 0.045 * x * x - 0.012 * y * y);
    }
    // Transform the smooth normals by the inverse transpose of the bend.
    const norm = g.attributes.normal,
      normal = new T.Vector3();
    for (let i = 0; i < norm.count; i++) {
      normal.fromBufferAttribute(norm, i);
      normal.x += 0.09 * pos.getX(i) * normal.z;
      normal.y += 0.024 * pos.getY(i) * normal.z;
      normal.normalize();
      norm.setXYZ(i, normal.x, normal.y, normal.z);
    }
    return mesh(shield, g, material, 0, 0, z);
  }
  layer(boundary, 1, -0.23, 0.29, 0.088, violet);
  layer(boundary, 1, 0.062, 0.077, 0.052, edge);
  layer(boundary, 0.929, 0.146, 0.062, 0.05, ink);
  layer(boundary, 0.9, 0.208, 0.04, 0.032, glow);
  layer(boundary, 0.875, 0.235, 0.04, 0.042, violet);
  const face = metal(0x5036ed, 0.34, 0.22, 0x100431);
  face.vertexColors = true;
  const pane = layer(boundary, 0.82, 0.28, 0.055, 0.042, face);
  const position = pane.geometry.attributes.position,
    shades = [];
  for (let i = 0; i < position.count; i++) {
    const k = Math.max(0, Math.min(1, 0.45 + position.getY(i) * 0.38 - position.getX(i) * 0.19));
    const c = new T.Color("#160846").lerp(new T.Color("#eeeaff"), k);
    shades.push(c.r, c.g, c.b);
  }
  pane.geometry.setAttribute("color", new T.Float32BufferAttribute(shades, 3));
  const tick = new T.Shape();
  tick.moveTo(-0.7, 0.06);
  tick.lineTo(-0.53, 0.24);
  tick.lineTo(-0.19, -0.09);
  tick.lineTo(0.52, 0.64);
  tick.lineTo(0.71, 0.45);
  tick.lineTo(-0.19, -0.47);
  tick.closePath();
  layer(tick, 0.95, 0.372, 0.055, 0.042, ink);
  layer(tick, 0.95, 0.437, 0.075, 0.04, silver);

  function light(color, intensity, x, y, z) {
    const key = new T.DirectionalLight(color, intensity);
    key.position.set(x, y, z);
    scene.add(key);
  }
  light(0xf6f5ff, 2.6, -4, 5, 4);
  light(0x8ceaff, 3, 4, 1, -2);
  light(0x9450ff, 2, -2, -5, 2);
  const point = new T.PointLight(0x9970ff, 8, 5);
  point.position.set(0, -1.6, 1.4);
  scene.add(point);
  const base = new T.Group();
  base.position.y = -1.72;
  scene.add(base);
  const ring = (parent, r, t, y, m) => {
    const band = mesh(parent, new T.TorusGeometry(r, t, 10, 128), m, 0, y);
    band.rotation.x = Math.PI / 2;
    return band;
  };
  for (const [r, h, y, m] of [
    [1.86, 0.11, -0.16, ink],
    [1.75, 0.064, -0.08, edge],
    [1.65, 0.088, 0, ink],
  ]) {
    mesh(base, new T.CylinderGeometry(r, r, h, 120), m, 0, y);
  }
  ring(base, 1.83, 0.015, -0.1, glow);
  ring(base, 1.62, 0.028, 0.04, violet);
  ring(base, 1.45, 0.014, 0.05, glow);
  ring(base, 1.1, 0.012, 0.055, violet);
  const halo = new T.MeshBasicMaterial({
    color: 0x9868ff,
    transparent: true,
    opacity: 0.047,
    depthWrite: false,
    blending: T.AdditiveBlending,
  });
  for (let i = 1; i <= 8; i++) ring(base, 1.45, 0.018 + i * 0.022, 0.05, halo);
  const tracks = [];
  const texture = document.createElement("canvas");
  texture.width = texture.height = 128;
  const ctx = texture.getContext("2d");
  const aura = ctx.createRadialGradient(64, 64, 0, 64, 64, 64);
  aura.addColorStop(0, "#ffffffed");
  aura.addColorStop(0.18, "#c49aff96");
  aura.addColorStop(0.48, "#9a65ff35");
  aura.addColorStop(1, "#9966ff00");
  ctx.fillStyle = aura;
  ctx.fillRect(0, 0, 128, 128);
  const glowMap = new T.CanvasTexture(texture);
  const flare = new T.SpriteMaterial({
    map: glowMap,
    transparent: true,
    blending: T.AdditiveBlending,
    depthWrite: false,
  });

  for (let i = 0; i < 2; i++) {
    const orbit = new T.Group();
    orbit.rotation.z = i ? 0.37 : -0.43;
    orbit.rotation.x = i ? 0.19 : -0.08;
    scene.add(orbit);
    const radius = i ? 2.34 : 2.74;
    const line = new T.MeshBasicMaterial({
      color: i ? 0x8be9ff : 0xbba8ff,
      transparent: true,
      opacity: i ? 0.44 : 0.58,
    });
    ring(orbit, radius, 0.006, 0, line);
    for (let j = 0; j < 3; j++) {
      const particle = new T.Group();
      orbit.add(particle);
      const r = [0.086, 0.126, 0.058][j];
      mesh(
        particle,
        new T.SphereGeometry(r, 24, 16),
        j === 1 ? edge : new T.MeshBasicMaterial({ color: i ? 0x73fff9 : 0xf2c6ff }),
      );
      const sprite = new T.Sprite(flare);
      sprite.scale.setScalar(r * 9);
      particle.add(sprite);
      tracks.push({
        particle,
        radius,
        phase: (j * Math.PI * 2) / 3 + i * 1.7,
        speed: i ? 0.3 : -0.23,
      });
    }
  }
  // Pointer input controls inertia, with a gentle return to a readable resting angle.
  let frame = 0,
    t = 0,
    last = 0,
    visible = true,
    drag = null,
    yaw = -0.41,
    pitch = 0.06,
    v = 0,
    px = 0,
    py = 0,
    ready = false;
  const resize = () => {
    let { clientWidth: w, clientHeight: h } = host;
    if (!h || !w) return;
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    camera.position.set(0, 1.3, Math.max(8.24, 10.18 / camera.aspect));
    camera.lookAt(0, -0.15, 0);
    camera.updateProjectionMatrix();
    schedule();
  };
  function draw(now) {
    frame = 0;
    if (!visible) return;
    const dt = Math.min(0.05, Math.max(0, (now - last) / 1000));
    last = now;
    if (!paused.current) t += dt;
    if (!drag && !paused.current) {
      yaw += v * dt;
      v *= Math.exp(-5 * dt);
      let diff = -0.4 + 0.22 * Math.sin(0.79 * t) + px * 0.37 - yaw;
      yaw += Math.atan2(Math.sin(diff), Math.cos(diff)) * (1 - Math.exp(-2 * dt));
      pitch += (0.055 + py * 0.24 - pitch) * (1 - Math.exp(-4 * dt));
    }
    shield.rotation.set(pitch, yaw, 0.055 * Math.sin(t * 0.9), "YXZ");
    shield.position.y = 0.17 + 0.091 * Math.sin(t * 1.55);
    for (const { particle, radius, phase, speed } of tracks) {
      let a = phase + t * speed;
      particle.position.set(radius * Math.cos(a), 0, radius * Math.sin(a));
    }
    point.intensity = 7 + 2 * Math.sin(t * 1.55);
    renderer.render(scene, camera);
    if (!ready) {
      ready = true;
      loaded();
    }
    if (!paused.current) schedule();
  }
  function schedule() {
    if (!frame && visible) frame = requestAnimationFrame(draw);
  }
  function down(e) {
    if (e.button !== 0) return;
    drag = { x: e.clientX, y: e.clientY, start: e.clientX, travel: 0 };
    host.setPointerCapture(e.pointerId);
    v = 0;
  }
  function move(e) {
    let b = host.getBoundingClientRect();
    px = (e.clientX - b.left) / b.width - 0.5;
    py = (e.clientY - b.top) / b.height - 0.5;
    if (drag) {
      let dx = e.clientX - drag.x,
        dy = e.clientY - drag.y;
      drag.travel += Math.abs(dx) + Math.abs(dy);
      yaw += dx * 0.014;
      pitch = Math.min(0.9, Math.max(-0.9, pitch + dy * 0.009));
      v = Math.min(6, Math.max(-6, dx * 0.45));
      drag.x = e.clientX;
      drag.y = e.clientY;
      schedule();
    }
  }
  function up(e) {
    if (drag && drag.travel > 5) host.dataset.dragged = "yes";
    drag = null;
  }
  const events = {
    pointerdown: (e) => {
      delete host.dataset.dragged;
      down(e);
    },
    pointermove: move,
    pointerup: up,
    pointercancel: up,
    pointerleave: () => {
      px = 0;
      py = 0;
    },
  };
  Object.entries(events).forEach(([k, fn]) => host.addEventListener(k, fn));
  const observer = new ResizeObserver(resize);
  observer.observe(host);
  const view = new IntersectionObserver(([entry]) => {
    visible = entry.isIntersecting;
    if (visible) schedule();
  });
  view.observe(host);
  host.appendChild(canvas);
  resize();
  return {
    schedule,
    dispose() {
      observer.disconnect();
      view.disconnect();
      cancelAnimationFrame(frame);
      Object.entries(events).forEach(([k, fn]) => host.removeEventListener(k, fn));
      scene.traverse((o) => {
        o.geometry?.dispose();
        o.material?.dispose();
      });
      glowMap.dispose();
      env.dispose();
      renderer.dispose();
      renderer.forceContextLoss();
      canvas.remove();
    },
  };
}

function ShieldScene({ go }) {
  const host = useRef(),
    scene = useRef(),
    stop = useRef(matchMedia("(prefers-reduced-motion: reduce)").matches);
  const [paused, setPaused] = state(stop.current),
    [loaded, ready] = state(false);
  effect(() => {
    try {
      scene.current = buildShield(host.current, stop, () => ready(true));
    } catch {
      ready(false);
    }
    return () => scene.current?.dispose();
  }, []);
  return (
    <div className="studio">
      <button
        ref={host}
        aria-label="Explore fraud rings"
        className="model"
        title="Drag to rotate or select to explore fraud rings"
        onClick={(e) => {
          if (e.detail === 0 || !e.currentTarget.dataset.dragged) go(2);
        }}
      >
        {!loaded && (
          <span className="fallback">
            <ShieldCheck strokeWidth={1.3} />
          </span>
        )}
      </button>
      <div className="sceneControl">
        {loaded && (
          <>
            <span>
              <Rotate3d size={15} /> Drag to rotate
            </span>
            <button
              aria-label={paused ? "Resume animation" : "Pause animation"}
              onClick={() => {
                stop.current = !paused;
                setPaused(!paused);
                scene.current?.schedule();
              }}
            >
              {paused ? <Play size={13} /> : <Pause size={13} />}
            </button>
          </>
        )}
      </div>
    </div>
  );
}
function App() {
  let [d, update] = state(null),
    [s, status] = state({}),
    [p, page] = state(currentPage),
    [item, open] = state(null),
    [target, select] = state(null),
    [filter, query] = state(""),
    [menu, toggle] = state(false),
    [dark, theme] = state(localStorage.theme === "dark"),
    [error, fail] = state(""),
    version = useRef(-1);
  const live=useRef(null),pending=useRef(false),stepping=useRef(null)
  async function refresh() {
    let v = await api("status");
    if (v.version !== version.current) {
      let data = await api("overview");
      version.current = data.version;
      update(data);
    }
    live.current=v; status(v);
  }
  effect(() => {
    let active = false;
    async function tick() {
      if (active || pending.current) return;
      if(live.current?.hosted && !live.current.playing && version.current>=0)return;
      active = true;
      try {
        if(live.current?.hosted && live.current.playing){stepping.current=api("step",{});await stepping.current;stepping.current=null;if(pending.current)return}
        await refresh();
        fail((x) => (x === "Connection lost" ? "" : x));
      } catch {
        fail("Connection lost");
      } finally {
        active = false;
      }
    }
    tick();
    let interval = setInterval(tick, 950);
    return () => clearInterval(interval);
  }, []);
  effect(() => {
    localStorage.theme = dark ? "dark" : "light";
    document.documentElement.classList.toggle("dark", dark);
  }, [dark]);
  const actions = useRef(Promise.resolve());
  function post(path, body = {}) {
    // Serialize writes so each request carries the previous response's session cookie.
    const execute = async () => {
      pending.current = true;
      if (path === "train" && live.current?.hosted)
        status(x => ({...x,busy:true,progress:"Training eight federated rounds for this session…"}));
      try {
        fail("");
        if (stepping.current) await stepping.current.catch(() => {});
        const result = await api(path, body);
        if (path !== "poison") await refresh();
        return result;
      } catch (e) {
        fail(e.message);
        if (live.current?.hosted) status(live.current);
      } finally {
        pending.current = false;
      }
    };
    actions.current = actions.current.then(execute, execute);
    return actions.current;
  }
  effect(() => {
    const change = () => {
      page(currentPage());
      query("");
      open(null);
      toggle(false);
      window.scrollTo(0, 0);
    };
    window.addEventListener("hashchange", change);
    return () => window.removeEventListener("hashchange", change);
  }, []);
  function go(i, q = "") {
    if (location.hash !== "#" + routes[i]) history.pushState(null, "", "#" + routes[i]);

    page(i);
    query(q);
    open(null);
    toggle(false);
    window.scrollTo(0, 0);
  }
  function ring(r) {
    select(r);
    go(2);
  }
  effect(() => {
    if (!menu) return;
    const onKey = e => { if (e.key === "Escape") toggle(false) };
    const wide = matchMedia("(min-width: 991px)");
    const dismiss = () => toggle(false);
    wide.addEventListener("change", dismiss);
    window.addEventListener("keydown", onKey);
    document.querySelector(".closeNav")?.focus({ preventScroll: true });
    return () => {
      wide.removeEventListener("change", dismiss);
      window.removeEventListener("keydown", onKey);
    };
  }, [menu]);
  if (!d) return <div className="body">{error || "Connecting to PrismWatch…"}</div>;
  const shared = { d, s, go, open, ring, post };
  return (
    <>
      {menu && <div className="navShade" aria-hidden="true" onClick={() => toggle(false)} />}
      <aside id="navigation" aria-label="PrismWatch navigation" className={menu ? "open" : ""}>
        <div className="brand row">
          <span className="logo">
            <ShieldCheck size={25} />
          </span>
          PrismWatch
          <button aria-label="Close menu" className="closeNav" onClick={() => toggle(false)}><X size={20}/></button>
        </div>
        <div className="caption">Workspace</div>
        <button
          aria-current={p === HOME ? "page" : undefined}
          className={p === HOME ? "on" : ""}
          onClick={() => go(HOME)}
        >
          <House size={18} />
          Home
        </button>
        {pages.map(([name, Icon], i) => (
          <React.Fragment key={name}>
            {[3, 5].includes(i) && (
              <div className="caption">{{ 3: "Intelligence", 5: "Governance" }[i]}</div>
            )}
            <button
              aria-current={p === i ? "page" : undefined}
              className={p === i ? "on" : ""}
              onClick={() => go(i)}
            >
              <Icon size={18} />
              {name}
            </button>
          </React.Fragment>
        ))}
        <div className="foot">
          <div className="row">
            <i className="dot" />
            {s.busy ? "Training" : error === "Connection lost" ? "Offline" : "Network online"}
          </div>
          <small>CFIN · PaySim simulation</small>
        </div>
      </aside>
      <main inert={menu || item ? "" : undefined}>
        <header className="spread">
          <div className="row">
            <button className="menu icon" aria-label="Menu" aria-controls="navigation" aria-expanded={menu} onClick={() => toggle(true)}>
              <Menu size={19} />
            </button>
            <button className="mobileBrand" onClick={() => go(HOME)} aria-label="PrismWatch home">
              <span className="logo"><ShieldCheck size={20}/></span>PrismWatch
            </button>
            <b>CFIN</b>
            <ChevronRight size={15} />
            <small>{p === HOME ? "Home" : pages[p][0]}</small>
          </div>
          <div className="row">
            <span className="badge purple hide">Simulated data</span>
            <button aria-label="Toggle theme" className="icon" onClick={() => theme(!dark)}>
              {dark ? <Sun size={19} /> : <Moon size={19} />}
            </button>
            <button aria-label="Broadcasts" className="icon" onClick={() => open("news")}>
              <Bell size={19} />
              {Object.keys(d.confirmed).length || ""}
            </button>
            <div className="glyph purple">
              <ShieldCheck size={18} />
            </div>
          </div>
        </header>
        <div className="body">
          {p !== HOME && (
            <div className="spread title">
              <div>
                <h1>{p === 0 ? "Network overview" : pages[p][0]}</h1>
                <p className="sub">
                  {
                    [
                      "Collaborative fraud intelligence across simulated banks",
                      "Investigate suspicious transactions by risk and simulation date.",
                      "Shared receiver fingerprints across institutions",
                      "Compare each bank with the shared model.",
                      "Explore the measured effects of training noise.",
                      "Manage training and review protected transfers.",
                      "Data handling and privacy review",
                    ][p]
                  }
                </p>
              </div>
              <div className="actions">
                <button disabled={s.busy} onClick={() => post("replay/" + !s.playing)}>
                  {s.playing ? <Pause size={15} /> : <Play size={15} />}
                  {s.playing ? "Pause replay" : "Replay PaySim"}
                </button>
                <button className="primary" disabled={s.busy} onClick={() => open("new")}>
                  <Plus size={17} />
                  Score transaction
                </button>
              </div>
            </div>
          )}
          {error && <div className="notice error line">{error}</div>}
          {s.training && !s.busy && <div className="notice line">Your session model is active for scoring and replay · {s.training.rounds.length} rounds · {pct(s.training.recall)} recall · {pct(s.training.precision)} precision. Charts show the saved benchmark.</div>}
          {s.progress && <div className="notice line">{s.progress}</div>}
          {s.last && (
            <div className="notice spread line">
              <span>
                <Radio size={16} /> Session · {num(s.processed)} scored · {s.last.bank} {s.last.kind}{" "}
                · {pct(s.last.score)}
              </span>
              <button className="link" onClick={() => open(s.last)}>
                Inspect latest
              </button>
            </div>
          )}
          {
            [
              <Overview {...shared} />,
              <List {...shared} filter={filter} />,
              <Rings d={d} target={target} search={(q) => go(1, q)} />,
              <Performance d={d} />,
              <Privacy d={d} />,
              <Admin {...shared} />,
              <Compliance />,
              <HomeScreen {...shared} />,
            ][p]
          }
        </div>
      </main>
      {item && (
        <Drawer
          {...shared}
          item={item}
          error={error}
          close={() => {
            open(null);
            fail("");
          }}
        />
      )}
    </>
  );
}
createRoot(document.getElementById("root")).render(<App />);
"""
