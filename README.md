# Automated Pizza Factory

**PizzaLine 2.0**: a simulated pizza production line with two **ABB CRB 1100**
robots, built in **ABB RobotStudio 2025.5** (RobotWare 7.21). It forms the base,
adds the sauce, places the toppings, bakes the pizza, boxes it and moves the box
to the delivery window.

![The whole line running](images/line.png)

![Simulation of the whole line at 6x speed](images/line.gif)

*The line running, shown at 6× speed.*

## The process

```mermaid
flowchart LR
    A[Dough former] --> B[Sauce dispenser]
    B --> C[Robot 1: toppings]
    C --> D[Oven]
    D --> E[Robot 2: packaging]
    F[Box former] --> E
    E --> G[Pusher]
    G --> H[Accumulation table]
    H --> I[Delivery window]
```

1. A base leaves the dough former.
2. A line sensor stops it under the dispenser, the nozzle lowers and adds the sauce.
3. Robot 1 places three pepperoni slices taken from a magazine.
4. The oven door opens, the pizza goes in and comes out baked through the exit
   tunnel.
5. Robot 2 puts the pizza in a box and closes it with a lid from the stack.
6. A pusher moves the box to the accumulation table, towards the delivery window.

One **start** and one **stop** button control the line. Stop finishes the cycle in
progress before halting. A beacon shows the state: green while running, amber
while finishing, red when stopped.

## Robot 1: toppings

![Robot 1 placing pepperoni on a pizza](images/robot1-topping.gif)

*Shown at 3× speed.*

Robot 1 carries a vacuum tool. For each slice it moves above the magazine, picks
the top unit, places it on the pizza and retracts. The positions are stored in the
arrays `pPep{3}` and `pDeja{3}` and handled with a `FOR` loop; approach points are
computed with `Offs`. When it finishes, it releases the pizza and asks the
magazine for new slices.

Source: [`MainR1.mod`](rapid/R1_Topping/MainR1.mod)

## Robot 2: packaging

![Robot 2 boxing a pizza](images/robot2-packaging.gif)

*Shown at 3× speed.*

Robot 2 carries a paddle with suction cups. It waits for a baked pizza and an
empty box, moves the pizza into the box, places the lid, presses it down and
signals that the box is closed. Joint targets (`MoveAbsJ`) fix the arm
configuration between work areas, and slow linear moves are used for the final
approach.

Source: [`MainR2.mod`](rapid/R2_Packaging/MainR2.mod)

## Signals

| Controller | Signal | Type | Meaning |
|---|---|---|---|
| Station | `diMarcha` | DI | Start button |
| Station | `diParo` | DI | Stop button (end of cycle) |
| `R1_Topping` | `diPizzaEnR1` | DI | A pizza is waiting at Robot 1 |
| `R1_Topping` | `doVacio` | DO | Vacuum on |
| `R1_Topping` | `doToppingFin` | DO | Toppings done, release the pizza |
| `R1_Topping` | `doNuevaPep` | DO | Refill the pepperoni magazine |
| `R2_Encajado` | `diPizzaEnR2` | DI | A baked pizza is waiting at Robot 2 |
| `R2_Encajado` | `diCajaLista` | DI | An empty box is in position |
| `R2_Encajado` | `doVacioPizza` | DO | Vacuum on for the pizza |
| `R2_Encajado` | `doVacioTapa` | DO | Vacuum on for the lid |
| `R2_Encajado` | `doSacaPizza` | DO | Take the pizza off the conveyor queue |
| `R2_Encajado` | `doCajaCerrada` | DO | Box closed, send it out |

## Station logic

The machines are driven by RobotStudio Smart Components:

- **Conveyors:** products are moved geometrically, with a `Queue` and a
  `LinearMover`, so each one stops exactly where it is needed.
- **Detection:** line sensors at every station.
- **Parts:** `Source` components create them, and `Attacher` / `Detacher`
  components let the robot tools carry them.
- **Sequencing:** logic gates, delays and set/reset latches.
- **Safety check:** two collision sets, `Colision_R1` and `Colision_R2`, cover each
  robot and tool against the nearby equipment.

## How to run it

You need RobotStudio 2025.5 or compatible, with RobotWare 7.21.

> **Use a short folder path.** RobotStudio builds the virtual controllers inside
> the project folder. If the path gets too long, the robots start **without their
> RAPID program**.

**Option A · Pack & Go**

1. Download [`PizzaLine.rspag`](pack-and-go/PizzaLine.rspag) and open it in
   RobotStudio.
2. In the *Unpack & Work* wizard, choose a short destination such as `C:\RS`.

**Option B · Project folder**

1. Clone the repository, or download it as a ZIP, into a short path such as
   `C:\RS\automated-pizza-factory`. Keep the repository folder path under 90
   characters.
2. Open `project\PizzaLine.rsproj`. The first time, wait a couple of minutes while
   both controllers are built.

The empty `.gitkeep` files are needed: without those folders the controllers do
not load their programs.

**Start the line**

1. In the *Simulation* tab, press *Reset* and then *Play*.
2. Open the *I/O Simulator*, select the station signals and press `diMarcha`.
3. Press `diParo` to stop at the end of the cycle.

## 3D environment

The machines and the room were generated with Python scripts that write OBJ files,
using only the standard library:

```text
python genera_entorno.py Entorno
```

## Repository layout

```text
rapid/             RAPID source of each robot
project/           RobotStudio project
pack-and-go/       Packaged station
3d-environment/    Python generators and the OBJ/MTL files
images/            Screenshot and animations
```

Comments and identifiers in the code are in Spanish.

---

Coursework project. ABB, RobotStudio and RAPID are trademarks of ABB.
