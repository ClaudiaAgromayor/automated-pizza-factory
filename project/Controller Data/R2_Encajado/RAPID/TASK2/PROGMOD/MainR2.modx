MODULE MainR2
    ! =====================================================================
    ! PizzaLine 2.0 - R2_Encajado (CRB 1100, pala con 3 ventosas tPalaR2)
    ! Cuando la pizza cocida esta parada en R2 (diPizzaEnR2) y hay una caja
    ! vacia en su sitio (diCajaLista):
    !   1) coge la pizza de la Cinta 3 y la deja dentro de la caja
    !   2) coge una tapa de la pila y la pone encima de la caja
    !   3) avisa con doCajaCerrada: la estacion libera la caja (sale por
    !      CintaCajas), libera la Cinta 3 y prepara caja y tapa nuevas.
    ! Coordenadas en mm, wobj0 de R2 (base de R2 en x=1250 del mundo):
    !   punto_R2 = punto_mundo - (1250, 0, 0)
    ! Geometria (mundo):  pizza cocida en C3, centro (1250, 300), cara sup. z=222 (con pepperonis)
    !                     caja en CintaCajas, centro (1250,-300), fondo z=205, borde z=245
    !                     pila de tapas, centro (1500, 0), cara sup. z=215
    ! =====================================================================
    PERS tooldata tPalaR2 := [TRUE,[[0,0,65],[1,0,0,0]],[0.8,[0,0,30],[1,0,0,0],0,0,0]];

    CONST num hAprox := 60;          ! aproximacion vertical (mm)
    CONST num tVacio := 0.4;         ! tiempo de actuacion del vacio (s)
    PERS num nCajas := 4;            ! contador de cajas cerradas

    ! --- puntos (11) ---
    CONST jointtarget jHomeR2  := [[0,0,0,0,90,0],[9E9,9E9,9E9,9E9,9E9,9E9]];   ! herramienta vertical, muneca recta
    ! Posiciones por ejes: fijan la configuracion antes de cada zona
    CONST jointtarget jPizza   := [[90,0,0,0,90,90],[9E9,9E9,9E9,9E9,9E9,9E9]];
    CONST jointtarget jCaja    := [[-90,0,0,0,90,-90],[9E9,9E9,9E9,9E9,9E9,9E9]];
    CONST robtarget pPizzaAprox:= [[0,300,330],[0,0,1,0],[0,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
    CONST robtarget pPizza     := [[0,300,222],[0,0,1,0],[0,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
    CONST robtarget pCajaAprox := [[0,-300,340],[0,0,1,0],[-1,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
    CONST robtarget pDejaPizza := [[0,-300,222],[0,0,1,0],[-1,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
    CONST robtarget pTapaAprox := [[250,0,330],[0,0,1,0],[0,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
    CONST robtarget pTapa      := [[250,0,215.5],[0,0,1,0],[0,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
    CONST robtarget pTapaCaja  := [[0,-300,256],[0,0,1,0],[-1,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
    CONST robtarget pPresion   := [[0,-300,250],[0,0,1,0],[-1,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];
    CONST robtarget pSalida    := [[0,-300,380],[0,0,1,0],[-1,0,0,0],[9E9,9E9,9E9,9E9,9E9,9E9]];

    PROC main()
        rInicioR2;
        WHILE TRUE DO
            WaitDI diPizzaEnR2, 1;      ! pizza cocida parada en R2
            WaitDI diCajaLista, 1;      ! caja vacia en su sitio
            rPizzaACaja;
            rTapar;
            rFinCaja;
        ENDWHILE
    ENDPROC

    PROC rInicioR2()
        ConfJ \Off;
        ConfL \Off;
        SetDO doVacioPizza, 0;
        SetDO doVacioTapa, 0;
        SetDO doSacaPizza, 0;
        SetDO doCajaCerrada, 0;
        MoveAbsJ jHomeR2, v500, fine, tPalaR2;
        WaitTime 5;                      ! pulso de arranque (Timer_4) limpia diPizzaEnR2
    ENDPROC

    ! Coger la pizza cocida de la Cinta 3 y dejarla dentro de la caja
    PROC rPizzaACaja()
        MoveAbsJ jPizza, v500, z20, tPalaR2;
        MoveL pPizzaAprox, v300, z10, tPalaR2;
        MoveL Offs(pPizza,0,0,hAprox), v300, fine, tPalaR2;
        MoveL pPizza, v50, fine, tPalaR2;
        SetDO doVacioPizza, 1;             ! Attacher_Pizza: la pizza se pega a la pala
        WaitTime tVacio;
        SetDO doSacaPizza, 1;           ! la saca de la cola de la Cinta 3
        WaitTime 0.2;
        SetDO doSacaPizza, 0;
        MoveL pPizzaAprox, v200, z10, tPalaR2;
        MoveAbsJ jPizza, v500, z50, tPalaR2;
        MoveAbsJ jHomeR2, v500, z50, tPalaR2;   ! gira por delante
        MoveAbsJ jCaja, v500, z50, tPalaR2;
        MoveL pCajaAprox, v300, z10, tPalaR2;
        MoveL pDejaPizza, v50, fine, tPalaR2;
        SetDO doVacioPizza, 0;             ! Detacher: la pizza queda en la caja
        WaitTime tVacio;
        MoveL pCajaAprox, v200, z10, tPalaR2;
    ENDPROC

    ! Coger una tapa de la pila y cerrar la caja
    PROC rTapar()
        MoveAbsJ jCaja, v500, z50, tPalaR2;
        MoveAbsJ jHomeR2, v500, z50, tPalaR2;
        MoveL pTapaAprox, v300, z10, tPalaR2;
        MoveL pTapa, v50, fine, tPalaR2;
        SetDO doVacioTapa, 1;
        WaitTime tVacio;
        MoveL pTapaAprox, v200, z10, tPalaR2;
        MoveAbsJ jHomeR2, v500, z50, tPalaR2;
        MoveAbsJ jCaja, v500, z50, tPalaR2;
        MoveL pCajaAprox, v300, z10, tPalaR2;
        MoveL pTapaCaja, v100, fine, tPalaR2;
        MoveL pPresion, v20, fine, tPalaR2;   ! asienta la tapa
        SetDO doVacioTapa, 0;
        WaitTime tVacio;
        MoveL pSalida, v200, fine, tPalaR2;
    ENDPROC

    PROC rFinCaja()
        MoveAbsJ jHomeR2, v500, fine, tPalaR2;
        SetDO doCajaCerrada, 1;          ! la caja sale y entra otra
        WaitDI diCajaLista, 0;
        WaitTime 1;
        SetDO doCajaCerrada, 0;
        Incr nCajas;
        TPWrite "R2: cajas cerradas = " \Num:=nCajas;
    ENDPROC
ENDMODULE