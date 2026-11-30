MODULE MainR1
    ! =====================================================================
    ! PizzaLine 2.0 - R1_Topping (CRB 1100, ventosa con piston)
    ! Cuando una pizza esta parada en R1 (diPizzaEnR1) coge los 3 pepperonis
    ! de la bandeja (3 unidades distintas) y los coloca sobre la pizza.
    ! Al terminar avisa con doToppingFin (la estacion baja el tope y libera
    ! la cinta) y repone la bandeja con doNuevaPep (3 Source).
    ! Coordenadas en mm, wobj0 (base de R1 en el origen del mundo).
    ! =====================================================================
    PERS tooldata tVentosaR1 := [TRUE,[[0,0,118],[1,0,0,0]],[0.5,[0,0,50],[1,0,0,0],0,0,0]];

    CONST num hAprox := 40;          ! altura de aproximacion vertical (mm)
    CONST num tVacio := 0.4;         ! tiempo para que actue el vacio (s)
    PERS num nPizzas := 6;           ! contador de pizzas terminadas

    CONST robtarget pHome      := [[0,200,330],[0,0,1,0],[0,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
    CONST robtarget pPepAprox  := [[-280,60,280],[0,0,1,0],[-1,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
    CONST robtarget pEspera    := [[0,240,360],[0,0,1,0],[0,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];   ! espera sobre la cinta
    CONST robtarget pRevision  := [[0,300,320],[0,0,1,0],[0,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];   ! revision de la pizza terminada
    CONST robtarget pPizzaAprox:= [[0,300,290],[0,0,1,0],[0,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
    ! Cargador de pepperoni: 3 columnas separadas 40 mm; la unidad de arriba tiene la cara superior en z=233
    CONST robtarget pPep{3} := [
        [[-320,60,233],[0,0,1,0],[-1,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]],
        [[-280,60,233],[0,0,1,0],[-1,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]],
        [[-240,60,233],[0,0,1,0],[-1,0,-1,0],[9E9,9E9,9E9,9E9,9E9,9E9]]];
    ! Posiciones sobre la pizza (centro x=0, y=300; base z=215 + salsa 1 mm)
    CONST robtarget pDeja{3} := [
        [[-45,275,219],[0,0,1,0],[0,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]],
        [[45,275,219],[0,0,1,0],[0,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]],
        [[0,350,219],[0,0,1,0],[0,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]]];

    PROC main()
        rInicio;
        WHILE TRUE DO
            MoveJ pEspera, v500, fine, tVentosaR1;
            WaitDI diPizzaEnR1, 1;      ! pizza parada en el tope
            rTopping;
            rFinPizza;
        ENDWHILE
    ENDPROC

    PROC rInicio()
        ConfJ \Off;
        ConfL \Off;
        SetDO doVacio, 0;
        SetDO doToppingFin, 0;
        SetDO doNuevaPep, 0;
        MoveJ pHome, v500, fine, tVentosaR1;
        ! deja pasar el pulso de arranque de la estacion (Timer_4, 3-3.5 s)
        WaitTime 5;
        rReponer;
    ENDPROC

    ! Pulso para que el cargador suba una unidad nueva en cada columna
    PROC rReponer()
        SetDO doNuevaPep, 1;
        WaitTime 0.3;
        SetDO doNuevaPep, 0;
        WaitTime 1;
    ENDPROC

    PROC rTopping()
        FOR i FROM 1 TO 3 DO
            rCoger pPep{i};
            rDejar pDeja{i};
        ENDFOR
        MoveL pRevision, v200, fine, tVentosaR1;   ! comprueba los 3 ingredientes
        WaitTime 0.3;
        MoveJ pHome, v500, fine, tVentosaR1;
    ENDPROC

    PROC rCoger(robtarget p)
        MoveJ pPepAprox, v500, z10, tVentosaR1;
        MoveL Offs(p,0,0,hAprox), v300, fine, tVentosaR1;
        MoveL p, v50, fine, tVentosaR1;
        SetDO doVacio, 1;                ! Attacher: la unidad se pega a la ventosa
        WaitTime tVacio;
        MoveL Offs(p,0,0,hAprox), v100, fine, tVentosaR1;
    ENDPROC

    PROC rDejar(robtarget p)
        MoveJ pPizzaAprox, v500, z10, tVentosaR1;
        MoveL Offs(p,0,0,hAprox), v300, fine, tVentosaR1;
        MoveL p, v50, fine, tVentosaR1;
        SetDO doVacio, 0;                ! Detacher + la unidad entra en la cola de la cinta
        WaitTime tVacio;
        MoveL Offs(p,0,0,hAprox), v100, fine, tVentosaR1;
    ENDPROC

    PROC rFinPizza()
        SetDO doToppingFin, 1;           ! baja el tope y libera la cinta
        WaitDI diPizzaEnR1, 0;
        WaitTime 2.5;                    ! deja que la pizza salga del sensor antes de soltar el Reset
        SetDO doToppingFin, 0;
        Incr nPizzas;
        TPWrite "R1: pizzas terminadas = " \Num:=nPizzas;
        rReponer;                        ! la bandeja vuelve a tener 3 unidades
    ENDPROC
ENDMODULE