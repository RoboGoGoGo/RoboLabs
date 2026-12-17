# Awesome Robot Research Labs and Startups

**Website directory:** [Browse on RoboGoGoGo](https://robogogogo.com/resource/robolabs/).

A curated list of **robot research labs, industry research teams, startups and
robotics companies**. Topics include robot learning, generalist policies,
recursive self-improvement (RSI), perception, manipulation, locomotion and
real-world autonomy across tasks, environments and robot bodies.

**111 entries.** Baseline source review: **2026-12-02**; selected research-team and real-robot data sources checked **2026-12-07**; Niantic Spatial and Twelve Labs checked **2026-12-14**. Persim Labs checked **2026-12-16**.

**Evaluation tip.** When reviewing a result, look for a public task description, evaluation protocol, trial counts and failure examples. Distinguish a recorded demonstration from an independently repeatable test.

## Contents

- [Industry and open robotics research teams](#industry-and-open-robotics-research-teams) — 13
- [University labs, groups and centers](#university-labs-groups-and-centers) — 46
  - [North America](#north-america) · [Europe](#europe) · [East Asia](#east-asia)
  - [South and Southeast Asia](#south-and-southeast-asia) · [Oceania](#oceania)
  - [Latin America](#latin-america) · [Africa](#africa)
- [Research institutes and their robotics programs](#research-institutes-and-their-robotics-programs) — 10
- [Robotics startups and companies](#robotics-startups-and-companies) — 42
  - [Generalist robot models](#generalist-robot-models)
  - [Humanoid, mobile and research robot platforms](#humanoid-mobile-and-research-robot-platforms)
  - [Manipulation and industrial robot software](#manipulation-and-industrial-robot-software)
  - [Field, agricultural, aerial and marine robotics](#field-agricultural-aerial-and-marine-robotics)
- [Source notes](#source-notes) · [Contributing](#contributing) · [License](#license)

## Scope and reading guide

This is a selective directory, organized alphabetically within each section.
University entries include individual labs, departments and larger centers.
Company entries include startups, established businesses and subsidiaries;
inclusion does not imply independence, funding stage or a commercial endorsement.
Academic regional labels refer to the listed institutions, not researcher
nationalities. Organizations spanning several specialties appear once under a
representative category. Affiliations can overlap, so the total counts entries,
not independent legal organizations.

Each organization name links to its official site. **Overview** links identify an
official overview screened during review; **excerpt** links identify selected
official passages inspected when fuller access was limited. Focus descriptions
summarize these sources; the last column is editorial interpretation of research
relevance. These labels do not establish AGI, RSI, generalization, independent
performance or reproduction. No blanket claim of open code, weights or data is
made. [Source notes](#source-notes) describe specific limitations.

## Industry and open robotics research teams

| Organization · official site | Affiliation / scope | Focus · primary source | Research relevance (interpretation) |
|---|---|---|---|
| [Amazon Robotics research](<https://www.amazon.science/research-areas/robotics>) | Amazon | Robotic manipulation, learning and deployed autonomy. ([overview](<https://www.amazon.science/research-areas/robotics>)) | Learn from evaluation and experience collection at operational scale. |
| [Anthropic robotics research](<https://www.anthropic.com/>) | Anthropic | General-purpose language models connected to robot control tools. ([overview](<https://www.anthropic.com/research/claude-plays-robotics>)) | Separate model reasoning from controller/tool capability when evaluating improvement. |
| [Boden AI](https://www.boden.ai/) | Boden Intelligence | Real-robot learning data and deployment feedback. ([overview](https://www.boden.ai/post/joint-open-source-release-1-000-hours-of-real-world-robot-reinforcement-learning-data-rw-rl-dataset)) | Study collection, intervention and autonomous-rollout data as separate learning signals; inspect the released subset rather than assuming the full announced program is downloadable. |
| [Google DeepMind Robotics](<https://deepmind.google/models/gemini-robotics/>) | Google DeepMind | Embodied reasoning and vision-language-action models. ([overview](<https://deepmind.google/models/gemini-robotics/>)) | Study reasoning/action separation, generalization and adaptation across robot platforms. |
| [Hugging Face Robotics / LeRobot](<https://huggingface.co/lerobot>) | Hugging Face | Open robot learning software, models and datasets. ([overview](<https://huggingface.co/lerobot>)) | A practical source of interoperable training components and public data. |
| [Meta FAIR — embodied learning and world models](<https://ai.meta.com/research/>) | Meta | Predictive world representations and embodied learning. ([overview](<https://ai.meta.com/blog/v-jepa-2-world-model-benchmarks/>)) | Study reusable predictive representations for planning and adaptation. |
| [Niantic Spatial](<https://nianticspatial.com/>) | Spatial AI company / research team | Spatial reconstruction, visual localization and real-to-sim environments for robot training and evaluation. ([overview](<https://nianticspatial.com/embodied-ai>); [research](<https://nianticspatial.com/research>)) | Study captured environments, aligned collision geometry and visual representations for policy transfer to real deployment sites. |
| [Noematrix Lab](https://lab.noematrix.ai/) | Noematrix research team | Robot-agent skill libraries, execution feedback and targeted skill repair. ([overview](https://lab.noematrix.ai/blog/2-roborsi/)) | Examine whether retained execution knowledge improves later tasks under a fixed evaluation budget. |
| [NVIDIA GEAR](<https://research.nvidia.com/labs/gear/>) | NVIDIA | Generalist embodied agents, robot foundation models and simulation. ([overview](<https://research.nvidia.com/labs/gear/>)) | Reuse research on generalist policies, training data and simulation-based learning. |
| [OpenAI Robotics](<https://openai.com/>) | OpenAI | General-purpose robotics across model and control stacks. ([overview](<https://openai.com/careers/control-systems-software-engineer-robotics-san-francisco/>)) | Track the stated general-purpose objective and the interface from high-level models to actuators. |
| [SenseNova robotics](https://github.com/OpenSenseNova/SenseNova-RoboRSI) | SenseTime / OpenSenseNova | Robot-agent models and a public execution/evaluation framework. ([overview](https://github.com/OpenSenseNova/SenseNova-RoboRSI)) | Distinguish VLM reasoning, action tools and reusable experience when assessing improvement. |
| [Toyota Research Institute — robotics](<https://www.tri.global/>) | Toyota Research Institute | Robot manipulation, behavior learning and general-purpose robots. ([overview](<https://www.tri.global/our-work/robotics>)) | Track manipulation learning and the path from collected experience to reusable behaviors. |
| [Twelve Labs](<https://www.twelvelabs.io/>) | Video understanding company / research team | Marengo video search and curation; Pegasus timestamped action, hand and object labeling for egocentric robotics footage. ([overview](<https://www.twelvelabs.io/solutions/physical-ai>)) | Study video selection and structured annotations as inputs to robot learning; evaluate downstream policy gains separately. |

## University labs, groups and centers

### North America

| Organization · official site | Affiliation / scope | Focus · primary source | Research relevance (interpretation) |
|---|---|---|---|
| [Berkeley AUTOLAB](<https://autolab.berkeley.edu/>) | University of California, Berkeley · USA | Robot learning, manipulation and automation. ([overview](<https://autolab.berkeley.edu/>)) | Study reliable manipulation and data-driven physical evaluation. |
| [Berkeley Robot Learning Lab](<https://rll.berkeley.edu/>) | University of California, Berkeley · USA | Robot learning, reinforcement learning and generalizable skills. ([overview](<https://rll.berkeley.edu/>)) | A central source for policy acquisition, offline data and autonomous improvement methods. |
| [Berkeley Robotic AI & Learning (RAIL) Lab](<https://rail.eecs.berkeley.edu/>) | University of California, Berkeley · USA | Autonomously acquired flexible and adaptable behavior through robot learning. ([overview](<https://rail.eecs.berkeley.edu/>)) | Study autonomous skill acquisition, reinforcement learning and generalizable robot behavior. |
| [Brown Humans to Robots (H2R) Lab](<https://h2r.cs.brown.edu/>) | Brown University · USA | Human-robot collaboration, language and robot decision making. ([overview](<https://h2r.cs.brown.edu/>)) | Grounding instructions and planning in physical interaction. |
| [CMU Learning and Control for Agile Robotics (LeCAR) Lab](<https://lecar-lab.github.io/>) | Carnegie Mellon University · USA | Learning and control for adaptive, agile generalist robots. ([overview](<https://lecar-lab.github.io/>)) | Connecting adaptive control to general-purpose physical behavior. |
| [CMU Pathak Research Group](<https://deepakpathak.com/>) | Carnegie Mellon University · USA | Perception, learning and autonomous robot behavior. ([overview](<https://deepakpathak.com/>)) | Relevant to exploration, self-supervision and transferable robot learning. |
| [CMU Robots Perceiving and Doing (RPAD) Lab](<https://r-pad.github.io/>) | Carnegie Mellon University · USA | Learned robotic perception and control in dynamic, cluttered environments. ([overview](<https://r-pad.github.io/>)) | Study representations and policies that connect geometry with physical interaction. |
| [Columbia Creative Machines Lab](<https://www.creativemachineslab.com/>) | Columbia University · USA | Robot self-modeling, morphology, design and autonomous machine creation. ([overview](<https://www.creativemachineslab.com/>)) | Learning about robot bodies and the relation between design and capability. |
| [Georgia Tech Institute for Robotics and Intelligent Machines](<https://robotics.gatech.edu/>) | Georgia Institute of Technology · USA | Interdisciplinary robotics research center. ([overview](<https://robotics.gatech.edu/>)) | Track learning, manipulation and human interaction across member groups. |
| [MIT Improbable AI Lab](<https://improbableai.com/>) | Massachusetts Institute of Technology · USA | Learning-driven robotics, control and embodied intelligence. ([overview](<https://improbableai.com/>)) | Track learning from interaction across manipulation and locomotion. |
| [MIT Robot Locomotion Group](<https://groups.csail.mit.edu/locomotion/>) | Massachusetts Institute of Technology · USA | Robot planning, control, manipulation and locomotion. ([overview](<https://groups.csail.mit.edu/locomotion/>)) | Use model-based control and feasibility reasoning alongside learned policies. |
| [NYU General-purpose Robotics and AI (GRAIL) Lab](<https://robotics.engineering.nyu.edu/group/grail/>) | New York University · USA | Robot learning, sensory representations, adaptation and affordable robot platforms. ([overview](<https://robotics.engineering.nyu.edu/group/grail/>)) | Scaling experience collection and adapting behavior to new situations. |
| [Penn GRASP Laboratory](<https://www.grasp.upenn.edu/>) | University of Pennsylvania · USA | Research center spanning perception, learning and autonomous robots. ([overview](<https://www.grasp.upenn.edu/>)) | A broad source for embodied learning, control and evaluation across platforms. |
| [Stanford ILIAD](<https://iliad.stanford.edu/>) | Stanford University · USA | Interactive robot learning and decision making with people. ([overview](<https://iliad.stanford.edu/>)) | Learn how feedback and interaction guide useful acquisition. |
| [Stanford IRIS](<https://irislab.stanford.edu/>) | Stanford University · USA | Robot intelligence through learning, interaction and generalization. ([overview](<https://irislab.stanford.edu/>)) | Follow reusable learning and adaptation beyond a single task. |
| [Stanford Robotics and Embodied AI (REAL) Lab](<https://real.stanford.edu/>) | Stanford University · USA | Manipulation skills learned from demonstrations, simulation and physical interaction. ([excerpt](<https://systemx.stanford.edu/research/spotlight-research/realab-prof-shuran-song>)) | Learning useful skills from heterogeneous experience. |
| [Stanford Vision and Learning Lab](<https://svl.stanford.edu/>) | Stanford University · USA | Visual understanding, embodied intelligence and robot learning. ([overview](<https://svl.stanford.edu/>)) | Study perception-to-action generalization and embodied evaluation. |
| [Toronto Intelligent Systems Lab](<https://tisl.utm.utoronto.ca/>) | University of Toronto · Canada | Robot learning, scene representations, simulation and novel sensing modalities. ([overview](<https://tisl.utm.utoronto.ca/>)) | Connecting sensory representations with learning and evaluation. |
| [UT Austin Robot Perception and Learning Lab](<https://rpl.cs.utexas.edu/>) | University of Texas at Austin · USA | Robot perception, learning and general-purpose manipulation. ([overview](<https://rpl.cs.utexas.edu/>)) | Study scalable manipulation learning and simulation/data resources. |
| [UW Robotics and State Estimation Lab](<https://rse-lab.cs.washington.edu/>) | University of Washington · USA | Robot perception, state estimation and learning. ([overview](<https://rse-lab.cs.washington.edu/>)) | Relevant to uncertainty, spatial understanding and robot action. |
| [Waterloo Autonomous Systems Lab](<https://uwaterloo.ca/autonomous-systems-lab/>) | University of Waterloo · Canada | Learning-based planning, control, navigation and multi-robot coordination. ([overview](<https://uwaterloo.ca/autonomous-systems-lab/>)) | Decision making under uncertainty and interaction with clutter. |

### Europe

| Organization · official site | Affiliation / scope | Focus · primary source | Research relevance (interpretation) |
|---|---|---|---|
| [Bristol Robotics Laboratory](<https://www.bristolroboticslab.com/>) | University of Bristol / UWE Bristol · UK | Adaptive robotics, human-robot interaction, dexterity and autonomous systems. ([excerpt](<https://www.bristolroboticslab.com/about-us>)) | Robots that handle uncertain environments and flexible roles. |
| [Edinburgh Statistical Learning and Motor Control Group](<https://web.inf.ed.ac.uk/slmc>) | University of Edinburgh · UK | Robot motion synthesis, learning, adaptation and optimal control. ([overview](<https://web.inf.ed.ac.uk/slmc>)) | Learning motor behavior while accounting for physical dynamics. |
| [EPFL Learning Algorithms and Systems Laboratory](<https://www.epfl.ch/labs/lasa/>) | EPFL · Switzerland | Learning for robot control, interaction and manipulation. ([overview](<https://www.epfl.ch/labs/lasa/>)) | Study reusable skills, adaptation and interactive physical learning. |
| [ETH Zurich Autonomous Systems Lab](<https://asl.ethz.ch/>) | ETH Zurich · Switzerland | Autonomous systems, perception, planning and navigation. ([overview](<https://asl.ethz.ch/>)) | Relevant to functioning reliably in new environments. |
| [ETH Zurich Robotic Systems Lab](<https://rsl.ethz.ch/>) | ETH Zurich · Switzerland | Legged robotics, reinforcement learning and robust control. ([overview](<https://rsl.ethz.ch/>)) | Study physical adaptation, locomotion and learning/control integration. |
| [Imperial Robot Learning Lab](<https://www.robot-learning.uk/>) | Imperial College London · UK | Learning for robot manipulation and visual control. ([overview](<https://www.robot-learning.uk/>)) | Study data-efficient acquisition and robust visual manipulation. |
| [KTH Robotics, Perception and Learning](<https://www.kth.se/rpl>) | KTH Royal Institute of Technology · Sweden | Active perception, grasping, mobile robotics and decision making. ([overview](<https://www.kth.se/rpl>)) | Closing the perception-action loop across robot applications. |
| [Oxford Robotics Institute](<https://ori.ox.ac.uk/>) | University of Oxford · UK | Research institute covering robot autonomy, learning and perception. ([overview](<https://ori.ox.ac.uk/>)) | Track generalization in real environments and robust autonomous systems. |
| [TU Darmstadt Intelligent Autonomous Systems (IAS)](<https://www.ias.informatik.tu-darmstadt.de/>) | Technical University of Darmstadt · Germany | Robot learning, manipulation, control and cognitive approaches. ([excerpt](<https://www.ias.informatik.tu-darmstadt.de/Research/Overview22>)) | Learning new tasks and adapting behavior with models and control. |
| [TU Delft Cognitive Robotics](<https://www.tudelft.nl/en/me/about/departments/cognitive-robotics-cor>) | Delft University of Technology · Netherlands | Learning and autonomous control, robot dynamics, HRI and intelligent vehicles. ([overview](<https://www.tudelft.nl/en/me/about/departments/cognitive-robotics-cor/research/>)) | Connecting cognition, motion and physical interaction. |
| [TUM Munich Institute of Robotics and Machine Intelligence (MIRMI)](<https://www.mirmi.tum.de/en/mirmi/>) | Technical University of Munich · Germany | Embodied intelligence linking robot hardware, software and human-centered design. ([overview](<https://www.mirmi.tum.de/en/mirmi/>)) | Integration of learning, embodiment and real-world robotics systems. |
| [University of Tübingen Autonomous Learning Group](<https://martius-lab.github.io/>) | University of Tübingen · Germany | Autonomous learning, world models and intrinsically motivated exploration. ([overview](<https://martius-lab.github.io/>)) | A direct source for reward-free experience acquisition and reusable dynamics models. |

### East Asia

| Organization · official site | Affiliation / scope | Focus · primary source | Research relevance (interpretation) |
|---|---|---|---|
| [KAIST Robotics and Artificial Intelligence Lab](<https://railab.kaist.ac.kr/>) | KAIST · South Korea | Legged robots, reinforcement learning and robot design. ([excerpt](<https://sketchthefuture.kaist.ac.kr/people/jeminhwangbo>) · [excerpt](<https://me.kaist.ac.kr/download/2024%20KAIST%20ME_Biennial%20Report.pdf>)) | Study adaptation and robust physical behavior under changing terrain. |
| [Peking University Embodied Perception and InteraCtion (EPIC) Lab](<https://pku-epic.github.io/>) | Peking University · China | 3D perception, generalizable robot vision and embodied control. ([overview](<https://pku-epic.github.io/>)) | Scaling perception and interaction across complex physical scenes. |
| [Tsinghua AIR — embodied intelligence research](<https://air.tsinghua.edu.cn/>) | Tsinghua University · China | Embodied learning, deployment feedback and self-evolution research. ([overview](<https://air.tsinghua.edu.cn/info/1007/2566.htm>)) | Inspect the Zeva/Zetta line for context learning, correction and learning-loop evidence. |
| [Tsinghua Institute for Embodied Intelligence and Robotics](<https://www.au.tsinghua.edu.cn/>) | Tsinghua University · China | Cross-disciplinary institute for embodied intelligence and robotics. ([overview](<https://www.au.tsinghua.edu.cn/en/info/1062/3538.htm>)) | An institutional entry point for broad robot intelligence research. |
| [University of Tokyo JSK Robotics Laboratory](<https://www.jsk.t.u-tokyo.ac.jp/>) | University of Tokyo · Japan | Intelligent robot systems, perception and embodied behavior. ([overview](<https://www.jsk.t.u-tokyo.ac.jp/>)) | Study whole-system integration and capability across robot bodies. |

### South and Southeast Asia

| Organization · official site | Affiliation / scope | Focus · primary source | Research relevance (interpretation) |
|---|---|---|---|
| [IISc Human-interactive Robotics (HiRo) Lab](<https://hiro.cps.iisc.ac.in/>) | Indian Institute of Science · India | Robot manipulation, learning from human expertise and interaction under uncertainty. ([overview](<https://hiro.cps.iisc.ac.in/>)) | Human-guided acquisition and adaptation in unstructured environments. |
| [IISc Robert Bosch Centre for Cyber-Physical Systems](<https://cps.iisc.ac.in/>) | Indian Institute of Science · India | Robotics, machine learning and connected autonomous systems. ([excerpt](<https://cps.iisc.ac.in/about-us/>)) | Shared robotics infrastructure and learning/control across platforms. |
| [NUS Advanced Robotics Centre](<https://arc.nus.edu.sg/>) | National University of Singapore · Singapore | Human-robot collaboration, perception and navigation in dynamic environments. ([excerpt](<https://cde.nus.edu.sg/research-centres-and-facilities/advanced-robotics-centre-arc/>)) | A cross-disciplinary entry point for autonomy and interaction. |
| [NUS Collaborative, Learning, and Adaptive Robots (CLeAR) Lab](<https://clear.comp.nus.edu.sg/>) | National University of Singapore · Singapore | Human-robot teams, tactile perception and machine learning. ([overview](<https://clear.comp.nus.edu.sg/>)) | Feedback, touch and trust in collaborative robot learning. |

### Oceania

| Organization · official site | Affiliation / scope | Focus · primary source | Research relevance (interpretation) |
|---|---|---|---|
| [QUT Centre for Robotics](<https://www.qut.edu.au/research/centre-for-robotics>) | Queensland University of Technology · Australia | Robotic perception, visual learning, physical interaction and decision/control. ([excerpt](<https://www.qut.edu.au/research/centre-for-robotics>)) | Evaluation and learning in real-world robot systems. |
| [University of Sydney Australian Centre for Robotics](<https://www.sydney.edu.au/engineering/our-research/robotics-and-intelligent-systems/australian-centre-for-robotics.html>) | University of Sydney · Australia | Autonomous robots for agriculture, resources, aerospace and logistics. ([overview](<https://www.sydney.edu.au/engineering/our-research/robotics-and-intelligent-systems/australian-centre-for-robotics.html>)) | Field autonomy and integration beyond tabletop manipulation. |

### Latin America

| Organization · official site | Affiliation / scope | Focus · primary source | Research relevance (interpretation) |
|---|---|---|---|
| [USP Mobile Robotics Laboratory (LRM)](<https://crob.eesc.usp.br/pesquisa/laboratorios/lrm/>) | University of São Paulo · Brazil | Mobile robotics. ([overview](<https://crob.eesc.usp.br/pesquisa/laboratorios/lrm/>)) | A regional entry point for mobile-robot research and navigation. |

### Africa

| Organization · official site | Affiliation / scope | Focus · primary source | Research relevance (interpretation) |
|---|---|---|---|
| [Stellenbosch Electronic Systems Laboratory](<https://www.esl.sun.ac.za/>) | Stellenbosch University · South Africa | Control and automation of aerial and terrestrial autonomous vehicles. ([overview](<https://www.esl.sun.ac.za/>)) | Physical autonomy across vehicle types and operating conditions. |

## Research institutes and their robotics programs

| Organization · official site | Affiliation / scope | Focus · primary source | Research relevance (interpretation) |
|---|---|---|---|
| [AIST Intelligent Systems Research Institute](<https://www.isri.aist.go.jp/en/>) | AIST · Japan | Robotics, AI, sensing and control for cyber-physical systems. ([overview](<https://www.isri.aist.go.jp/en/organization/>)) | Task intelligence, field autonomy and trustworthy robot systems. |
| [Allen Institute for AI — embodied AI](<https://allenai.org/>) | Allen Institute for AI | Embodied agents, robot learning and evaluation resources. ([overview](<https://allenai.org/robotics>)) | Study generalization and reproducible embodied-agent evaluation. |
| [Beijing Academy of Artificial Intelligence — embodied AI](<https://www.baai.ac.cn/>) | Beijing Academy of Artificial Intelligence | AI research including embodied intelligence and robot models. ([excerpt](<https://www.baai.ac.cn/en/research>)) | Track open embodied-model and research infrastructure work. |
| [CSIRO Robotics](<https://research.csiro.au/robotics/>) | CSIRO · Australia | Robot autonomy for agriculture, mining, manufacturing and environmental work. ([overview](<https://research.csiro.au/robotics/>)) | Experience and evaluation across unstructured field environments. |
| [DFKI Robotics Innovation Center](<https://robotik.dfki-bremen.de/en/>) | German Research Center for Artificial Intelligence | Intelligent robots for varied terrestrial and other operating environments. ([overview](<https://robotik.dfki-bremen.de/en/>)) | Study adaptation and autonomy beyond fixed tabletop settings. |
| [Idiap Robot Learning & Interaction](<https://www.idiap.ch/en/research/groups/robot-learning-and-interaction>) | Idiap Research Institute · Switzerland | Manipulation acquisition through demonstrations, feedback and self-practice. ([overview](<https://www.idiap.ch/en/research/groups/robot-learning-and-interaction>)) | Combining efficient skill learning, intrinsic motivation and model-based control. |
| [IIT Artificial and Mechanical Intelligence](<https://ami.iit.it/>) | Italian Institute of Technology · Italy | Humanoid control, perception, planning and physical human-robot collaboration. ([excerpt](<https://ami.iit.it/>)) | Whole-body capability and interaction on humanoid research platforms. |
| [Inria Rainbow](<https://team.inria.fr/rainbow/>) | Inria / IRISA · France | Sensor-based control, interactive robotics and autonomy in unstructured environments. ([overview](<https://team.inria.fr/rainbow/>)) | Shared control, operator feedback and coordinated mobile robots. |
| [Robotics and AI Institute](<https://rai-inst.com/>) | Robotics and AI Institute | Research connecting robot intelligence and physical capabilities. ([overview](<https://rai-inst.com/>)) | Track learned control, manipulation and embodied reasoning. |
| [Shanghai AI Laboratory — embodied intelligence](<https://www.shlab.org.cn/>) | Shanghai AI Laboratory | Large-scale AI research including embodied intelligence. ([overview](<https://internrobotics.shlab.org.cn/>)) | Track robot models, shared data and embodied learning collaborations. |

## Robotics startups and companies

These groupings describe a primary area of interest. They are not rankings or
claims that every company trains generalist policies. Hardware, control and
specialist autonomy also matter to the broader robotics ecosystem.

### Generalist robot models

| Organization · official site | Affiliation / scope | Focus · primary source | Research relevance (interpretation) |
|---|---|---|---|
| [Dyna Robotics](<https://www.dynarobotics.ai/>) | Robotics company | Robot foundation models and manipulation deployment. ([overview](<https://www.dynarobotics.ai/>)) | Track experience/data strategies for useful reusable physical skills. |
| [Galaxea AI](<https://www.galaxea-ai.com/en/index.html>) | Robotics company | Embodied foundation models and dual-arm/mobile robot platforms. ([overview](<https://www.galaxea-ai.com/en/model-g07.html>)) | Study long-context policies, human-video transfer and hardware/model integration. |
| [Generalist](<https://generalistai.com/>) | Robotics company | Embodied foundation models and physical-experience scaling. ([overview](<https://generalistai.com/>)) | Study inference-time learning, adaptation and dexterity across embodiments. |
| [Genesis AI](<https://www.genesis.ai/>) | Robotics company | Robot foundation models, dexterous hardware and data collection. ([excerpt](<https://www.genesis.ai/news/press-release-gene-265>)) | Study simulation/data/model approaches to broad physical capability. |
| [Physical Intelligence](<https://www.pi.website/>) | Robotics company | Generalist robot policies and learning from demonstrations, corrections and autonomous experience. ([excerpt](<https://www.pi.website/blog/pistar06>)) | Study reusable policies and the transition from pretraining to experience-driven improvement. |
| [RLWRLD](<https://www.rlwrld.ai/en>) | Robotics company | Dexterity-focused robot foundation models and industry skill data. ([overview](<https://www.rlwrld.ai/en/company>)) | Study fine manipulation and human-to-robot skill transfer. |
| [Skild AI](<https://www.skild.ai/>) | Robotics company | Robot foundation models, in-context learning and physical self-play. ([overview](<https://www.skild.ai/blogs/physical-self-play>)) | Review experience-driven post-training and cross-robot generalization claims. |
| [X Square Robot](<https://x2robot.com/en>) | Robotics company | General embodied foundation models and manipulation robots. ([overview](<https://x2robot.com/en/about>)) | Track VLA/world-model integration and learning across tasks and embodiments. |

### Humanoid, mobile and research robot platforms

| Organization · official site | Affiliation / scope | Focus · primary source | Research relevance (interpretation) |
|---|---|---|---|
| [1X](<https://www.1x.tech/>) | Robotics company | Humanoid robotics and household-oriented physical intelligence. ([excerpt](<https://www.1x.tech/discover/1x-world-model-lab>)) | Study real-world data, world models and autonomous household behavior. |
| [AGIBOT](<https://www.agibot.com/>) | Robotics company | Embodied robot platforms, models and physical applications. ([overview](<https://www.agibot.com/>)) | Track large-scale robot data and general-purpose behavior research. |
| [Agile Robots](<https://www.agile-robots.com/>) | Robot platforms | Robot arms, hands, humanoids, mobile robotics and industrial physical AI. ([overview](<https://www.agile-robots.com/>)) | Integrating sensing, manipulation and robot software. |
| [Agility Robotics](<https://www.agilityrobotics.com/>) | Robotics company | Humanoid robots and practical industrial/logistics deployment. ([overview](<https://www.agilityrobotics.com/>)) | Learn how capability, reliability and robot operations are evaluated together. |
| [Apptronik](<https://apptronik.com/>) | Robotics company | General-purpose humanoid platforms and robot applications. ([overview](<https://apptronik.com/>)) | Track embodiment interfaces and the connection between learned models and real deployment. |
| [Boston Dynamics](<https://bostondynamics.com/>) | Robotics company | Mobile and humanoid robots, perception and deployed autonomy. ([overview](<https://bostondynamics.com/>)) | Track robust physical capabilities and their operating limits across environments. |
| [Figure](<https://www.figure.ai/>) | Robotics company | Humanoid robots and learned perception-to-action systems. ([overview](<https://www.figure.ai/>)) | Track generalist manipulation and whole-body execution. |
| [Fourier](<https://www.fftai.com/>) | Robotics company | Humanoid platforms and interactive robot systems. ([excerpt](<https://support.fftai.com/en/getting-started/general-information>)) | A platform/deployment perspective on embodied control and interaction. |
| [Franka Robotics](<https://franka.de/>) | Agile Robots | Force-sensitive robot arms and research/development platforms. ([overview](<https://franka.de/>)) | Hardware and interfaces for manipulation and robot-learning experiments. |
| [Galbot](<https://www.galbot.com/>) | Robotics company | Embodied intelligence and mobile manipulation. ([overview](<https://www.galbot.com/>)) | Study autonomous manipulation and generalization in operational environments. |
| [Generative Bionics](<https://gbionics.ai/>) | Humanoid platforms | Humanoid platforms and human-centered physical AI. ([excerpt](<https://gbionics.ai/>)) | Robot embodiment and physical collaboration with people. |
| [Hello Robot](<https://hello-robot.com/>) | Mobile manipulation | Stretch mobile manipulators with developer APIs and simulation interfaces. ([excerpt](<https://docs.hello-robot.com/>)) | Accessible hardware/software interfaces for learning and manipulation. |
| [LimX Dynamics](<https://www.limxdynamics.com/>) | Robotics company | Humanoid and legged robots with motion intelligence. ([overview](<https://www.limxdynamics.com/en/about>)) | Track locomotion, adaptation and learned whole-body capability. |
| [NEURA Robotics](<https://neura-robotics.com/>) | Robot platforms | Collaborative robots, humanoids and multimodal physical AI. ([overview](<https://neura-robotics.com/>)) | Connecting robot sensing, interaction and reusable intelligence. |
| [PAL Robotics](<https://pal-robotics.com/>) | Robot platforms | Mobile manipulators, humanoids and assistive research platforms. ([overview](<https://pal-robotics.com/>)) | Embodiment and software interfaces for locomotion, manipulation and HRI. |
| [Preferred Robotics](<https://www.pfrobotics.jp/>) | Robot platforms | Kachaka autonomous mobile transport robots. ([excerpt](<https://www.pfrobotics.jp/news/mTS1L7pg>)) | Robot mobility and application interfaces in human workspaces. |
| [Reflex Robotics](<https://www.reflexrobotics.com/>) | Robotics company | Robot systems for physical work and human-guided operation. ([overview](<https://www.reflexrobotics.com/>)) | Study experience collection and the transition from assistance toward autonomy. |
| [RobotEra](<https://www.robotera.com/>) | Robotics company | Humanoid robot platforms and dexterous hands. ([excerpt](<https://docs.cloud.robotera.com/en/>)) | Study hand/body control and physical skill learning. |
| [Sanctuary AI](<https://www.sanctuary.ai/>) | Robotics company | Physical AI for industrial automation and dexterous robot hardware. ([overview](<https://www.sanctuary.ai/>)) | Study contact-rich manipulation and reusable motor capabilities. |
| [Sunday Robotics](<https://www.sunday.ai/>) | Robotics company | Household manipulation and human skill-data capture. ([overview](<https://www.sunday.ai/>)) | Study acquisition of home skills and generalization across household layouts. |
| [Unitree Robotics](<https://www.unitree.com/>) | Robotics company | Quadruped and humanoid robot platforms. ([overview](<https://www.unitree.com/>)) | A hardware and control ecosystem for locomotion, manipulation and embodiment studies. |

### Manipulation and industrial robot software

| Organization · official site | Affiliation / scope | Focus · primary source | Research relevance (interpretation) |
|---|---|---|---|
| [Dexterity](<https://www.dexterity.ai/>) | Manipulation | Physical AI, world models and robot manipulation for logistics. ([overview](<https://www.dexterity.ai/>)) | Experience-driven planning and handling of diverse objects. |
| [Flexiv](<https://www.flexiv.com/>) | Manipulation | Force-controlled adaptive robot arms and automation. ([overview](<https://www.flexiv.com/>)) | Contact-rich behavior combining perception and force control. |
| [Intrinsic](<https://www.intrinsic.ai/>) | Industrial robot software | Robot software, skills, Flowstate and ROS-compatible capabilities. ([overview](<https://www.intrinsic.ai/>)) | Composing robot capabilities and connecting learning to industrial systems. |
| [Mujin](<https://mujin-corp.com/>) | Industrial autonomy | Robot control and intelligent automation for logistics and manufacturing. ([overview](<https://mujin-corp.com/company>)) | Planning and execution across industrial automation workflows. |
| [Persim Labs](<https://persimlabs.ai/>) | Dexterous manipulation · Redwood City | Human2Sim reconstructs hand and object motion from ordinary video, maps it to a robot hand and trains a controller in simulation. ([overview](<https://persimlabs.ai/blog/announcement/>)) | Compare how much physical calibration each task needs and whether a learned grasp transfers to another hand. |
| [PickNik Robotics](<https://picknik.ai/>) | Qualcomm | MoveIt Pro, manipulation software, simulation and robot development tools. ([overview](<https://picknik.ai/>)) | Bridging planning, debugging, teleoperation and learned behaviors. |
| [Telexistence](<https://tx-inc.com/en/>) | Manipulation | Retail manipulation, teleoperation and learning from remote-operator data. ([overview](<https://tx-inc.com/en/>)) | Using human interventions as experience for increasing autonomy. |

### Field, agricultural, aerial and marine robotics

| Organization · official site | Affiliation / scope | Focus · primary source | Research relevance (interpretation) |
|---|---|---|---|
| [ANYbotics](<https://www.anybotics.com/>) | Field robotics | ANYmal legged inspection robots, autonomous navigation and sensing. ([excerpt](<https://www.anybotics.com/robotics/anymal/>)) | Locomotion and autonomy in complex industrial sites. |
| [Burro](<https://burro.ai/>) | Agriculture | Autonomous mobile robots for agricultural transport and worksite operations. ([overview](<https://docs.burro.ai/faq>)) | Navigation and human cooperation in changing outdoor worksites. |
| [Carbon Robotics](<https://carbonrobotics.com/>) | Agriculture | AI-enabled laser weeding and agricultural autonomy. ([overview](<https://carbonrobotics.com/>)) | Perception and action under crop, terrain and field variation. |
| [FieldAI](<https://www.fieldai.com/>) | Robotics company | General robot autonomy in unstructured environments. ([overview](<https://www.fieldai.com/>)) | Study uncertainty-aware world modeling and cross-platform field autonomy. |
| [Saildrone](<https://www.saildrone.com/>) | Marine robotics | Autonomous maritime systems, sensing and ocean mapping. ([overview](<https://www.saildrone.com/>)) | Long-duration autonomy in changing marine environments. |
| [Zipline](<https://www.flyzipline.com/>) | Aerial robotics | Drone delivery systems for goods and medical supplies. ([overview](<https://www.flyzipline.com/>)) | Aerial robot operations and autonomy outside fixed indoor settings. |

## Source notes

The baseline sources were screened on **2026-12-02**; the Boden AI, Noematrix and
SenseNova entries were checked against their linked primary sources on
**2026-12-07**. Niantic Spatial's homepage, research listing and embodied AI
overview, and Twelve Labs' homepage and Physical AI overview, were checked on
**2026-12-14**. Sources were read at the overview or
excerpt level indicated
in each row. This is not a full review of every paper, codebase, dataset or
license, and it does not independently confirm deployment or marketing claims.
An access error, empty JavaScript page or bot challenge was not treated as a
successful content inspection; official excerpts or documentation are used where
available. A source review date is not its publication date.

- **OpenAI and Anthropic:** OpenAI's linked careers page supports a stated team
  direction. Anthropic's entry is a published robotics evaluation; it does not
  assert a dedicated robotics department.
- **Stanford REALab:** the current Stanford lab and institutional description are
  used rather than counting its former Columbia CAIR address as a separate lab.
- **Franka Robotics and PickNik:** their official sites identify Franka as part
  of Agile Robots and PickNik as a Qualcomm company. They are listed as distinct
  robotics offerings, not independent startups.
- **KAIST RAI Lab:** the institutional profile and departmental report support
  its identity and research scope. The report is historical (2024); direct access
  to the profile failed TLS verification during the initial check.
- **University of Tokyo JSK and USP LRM:** official overviews include older or
  limited project information. Inclusion does not confirm that every historical
  project is still active.
- **BAAI, NUS ARC, IISc RBCCPS, QUT, IIT AMI, TU Darmstadt IAS, Bristol Robotics,
  Generative Bionics, Preferred Robotics, Fourier and RobotEra:** selected official
  excerpts support their descriptions; some direct page retrievals exposed little
  text or failed. The linked sources remain the places to check fuller context.
- **Physical Intelligence, 1X and Hello Robot:** the linked research passages or
  developer documentation support the summaries; this review does not establish
  that all related training assets are publicly available.
- **ANYbotics:** selected official product passages describe inspection autonomy.
  They do not establish general-purpose learning or RSI.
- **Persim Labs** announced a $12 million seed round on 16 December 2026.
  We checked its [team page](https://persimlabs.ai/join/), company site and
  [research preview](https://persimlabs.ai/blog/announcement/#results) that day.
  In the sorting example, one system chooses a bin and another controls the hand.
  A correct grasp can still lead to a sorting error, so report both outcomes.
  The [piano experiment](https://persimlabs.ai/blog/announcement/#closing-loop)
  counts missed and extra notes across five successive versions of a performance.
  Repeated runs with the final controller would help establish reliability.
  The company offered a waitlist for its first model and described a dataset
  as forthcoming.
- **Twelve Labs:** the official Physical AI overview describes video curation and
  labeling services. Its reported video-understanding scores are company results;
  this review does not establish improved robot-policy performance or open access
  to model weights or training data.

## Contributing

Edit this README directly; keep the directory in this single file.

- Add organizations with a clear robotics research, robot-learning, platform or
  autonomy connection. Use a specific lab or program name when the parent
  institution covers much more than robotics.
- Link an official research page, institutional profile, project page or developer
  documentation that supports the focus description. Record the review date and
  any material inspection limits in the source notes.
- Check present affiliations and redirects. Avoid duplicate entries for a renamed
  lab or a lab that moved institutions; explain meaningful parent relationships.
- Keep descriptions brief and factual. Separate research interest from verified
  capability, and avoid unsupported performance, funding or leadership claims.
- Add code, model or dataset links only after checking the actual artifact and
  its terms. A GitHub link alone does not establish an open-source license or
  reproducible result.

## License

The original directory content in this repository is licensed under the
[MIT License](LICENSE). Linked datasets, software, models and other third-party
materials retain their respective publishers' licenses and access conditions.

## Licensing of original work

Original software is available under [Apache-2.0](LICENSE-APACHE); original
documentation and media are available under [CC BY 4.0](LICENSE-CONTENT).
See [LICENSING.md](LICENSING.md) for scope, existing licenses and third-party
exceptions.
