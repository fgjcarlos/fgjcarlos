<picture>
  <source media="(max-width: 600px)" srcset="assets/svg/hero-mobile.svg">
  <img alt="Carlos Fontán, industrial software developer. Live overview of his open-source tools: PLC gateway, MQTT broker control plane, Node-RED control center, HMI builder and AI connector." src="assets/svg/hero.svg" width="100%">
</picture>

<p>
  <a href="https://www.linkedin.com/in/fgjcarlos"><img alt="Connect with Carlos on LinkedIn" src="assets/svg/cta.svg" width="320"></a>
</p>

I'm an industrial software developer with a background in automation and robotics. I build the software between machines and the people who run them, from the HMI on the machine to the platform the business runs on. In my own time I build open-source tools I wish the industry already had; they're further down, running today.

## Current work

Today I build an end-to-end platform for aquaculture. The industry is specific; the architecture is universal: any operation that runs machines, collects their data and makes decisions on it needs the same layers.

<picture>
  <source media="(max-width: 600px)" srcset="assets/svg/platform-mobile.svg">
  <img alt="Current work in aquaculture: custom machine HMIs, control and sensors, edge devices, a data, business-logic and analytics platform used by biology and production teams, and AI agents with read-only data access over MCP." src="assets/svg/platform.svg" width="100%">
</picture>

- **Machines and sensors.** Machine control software and custom HMIs built in-house, not stock PLC panels, plus sensors publishing over MQTT Sparkplug B.
- **Edge.** Devices that control equipment and collect data right at the process.
- **Platform.** One system that manages a large volume of machine and sensor data and holds the business logic. That data adjusts the operating cycle as it runs, and its later analysis supports biometric decisions.
- **People.** Biologists and production teams use it every day to plan and run the operation.
- **AI.** An MCP server gives AI read-only access to the data, and chatbots and agents stay connected 24/7.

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
