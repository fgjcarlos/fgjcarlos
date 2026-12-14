<picture>
  <source media="(max-width: 600px)" srcset="assets/svg/hero-mobile.svg">
  <img alt="Carlos Fontán, industrial software developer. Live overview of his open-source tools: PLC gateway, MQTT broker control plane, Node-RED control center, HMI builder and AI connector." src="assets/svg/hero.svg" width="100%">
</picture>

<p>
  <a href="https://www.linkedin.com/in/fgjcarlos"><img alt="Connect with Carlos on LinkedIn" src="assets/svg/cta.svg" width="320"></a>
</p>

I'm an industrial software developer with a background in automation and robotics. My work is getting data out of machines and into software people actually use: gateways, brokers, Node-RED platforms, HMIs and dashboards. In my own time I build open-source tools I wish the industry already had. They're below, running today.

## What I work on

- **PLC to IT integration.** Get tags out of ControlLogix, CompactLogix and Codesys controllers into OPC UA, MQTT Sparkplug B and databases.
- **MQTT infrastructure.** Brokers, topic design, users and ACLs, and the observability to know they're healthy.
- **Node-RED platforms.** Flows, hardening, backups and settings changes with rollback.
- **HMIs and dashboards.** Operator screens and real-time dashboards that work on the floor and on a phone.
- **Edge deployments.** Docker on Linux and ARM gateways, close to the process.
- **AI in operations.** Practical LLM tooling wired to plant data, such as an MCP server for Node-RED.

## Units in service

State, last push and release are read from the GitHub API every day.

<a href="https://github.com/fgjcarlos/lgb"><picture><source media="(max-width: 600px)" srcset="assets/svg/lgb-mobile.svg"><img alt="LGB: bidirectional gateway from Rockwell ControlLogix / CompactLogix PLCs to OPC UA and MQTT Sparkplug B" src="assets/svg/lgb.svg" width="100%"></picture></a>

<a href="https://github.com/fgjcarlos/mcm"><picture><source media="(max-width: 600px)" srcset="assets/svg/mcm-mobile.svg"><img alt="MCM: control plane for Eclipse Mosquitto" src="assets/svg/mcm.svg" width="100%"></picture></a>

<details><summary><b>Watch MCM live traffic</b></summary><br><img alt="MCM web UI showing live MQTT traffic" src="assets/demos/mcm.gif" width="100%"></details>

<a href="https://github.com/fgjcarlos/nrcc"><picture><source media="(max-width: 600px)" srcset="assets/svg/nrcc-mobile.svg"><img alt="NRCC: control center for Node-RED" src="assets/svg/nrcc.svg" width="100%"></picture></a>

<details><summary><b>Watch NRCC</b></summary><br><img alt="NRCC dashboard showing Node-RED health" src="assets/demos/nrcc.gif" width="100%"></details>

<a href="https://github.com/fgjcarlos/tessera"><picture><source media="(max-width: 600px)" srcset="assets/svg/tessera-mobile.svg"><img alt="Tessera: drag-and-drop dashboards and HMIs for Node-RED" src="assets/svg/tessera.svg" width="100%"></picture></a>

<details><summary><b>Watch Tessera build a dashboard</b></summary><br><img alt="Tessera editor building a Node-RED dashboard" src="assets/demos/tessera.gif" width="100%"></details>

<a href="https://github.com/fgjcarlos/nodered-mcp"><picture><source media="(max-width: 600px)" srcset="assets/svg/nodered-mcp-mobile.svg"><img alt="nodered-mcp: MCP server that gives AI assistants access to Node-RED" src="assets/svg/nodered-mcp.svg" width="100%"></picture></a>

## Field experience

Beyond these repos I've worked hands-on with machine vision inspection, robotics and cobots, Codesys PLCs, ESP32 devices and Grafana, in manufacturing and process environments.

## Stack

| Layer | Tools |
|---|---|
| Plant floor | PLCs (Rockwell, Codesys) · OPC UA · MQTT · Sparkplug B · Node-RED · ESP32 |
| Backend | Go · Node.js · Express · Python · REST · WebSockets |
| Frontend | TypeScript · React · Next.js · Astro |
| Data & ops | PostgreSQL · MongoDB · Grafana · Docker · Linux / ARM |

## Get in touch

Working on something similar, want to try one of these tools or contribute? Message me on [LinkedIn](https://www.linkedin.com/in/fgjcarlos) or open an issue in any repo. Portfolio at [fgjcarlos.com](https://fgjcarlos.com), email [fgjcarlos@gmail.com](mailto:fgjcarlos@gmail.com).

<sub>I like building useful bridges between machines, data and people.</sub>
