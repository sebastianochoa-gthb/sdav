# app.py
# Capa 3 (Vista Web): Sistema de Alquiler de Vehículos con Streamlit
from datetime import date, timedelta
import streamlit as st
from servicios import db
from modelos import (
    CategoriaVehiculo,
    Vehiculo,
    Mantenimiento,
    Cliente,
    Alquiler,
    Pago,
)

# Configuración de la página
st.set_page_config(
    page_title="Sistema de Alquiler de Vehículos",
    page_icon="🚗",
    layout="wide",
)

METODOS_PAGO = ["efectivo", "transferencia", "tarjeta", "yape", "plin"]
TIPOS_PAGO = ["alquiler", "garantia", "penalidad", "devolucion"]
ESTADOS_VEHICULO = ["disponible", "alquilado", "mantenimiento"]

# ==========================================
# MENÚ LATERAL (NAVEGACIÓN)
# ==========================================
st.sidebar.title("🚗 Alquiler de Vehículos")
opcion = st.sidebar.radio(
    "Menú Principal",
    [
        "🚘 Flota y Categorías",
        "👥 Clientes",
        "🛠️ Mantenimientos",
        "📄 Nuevo Alquiler",
        "💳 Pagos y Alquileres",
        "📈 Rentabilidad",
    ],
)

# ==========================================
# 1. FLOTA Y CATEGORÍAS
# ==========================================
if opcion == "🚘 Flota y Categorías":
    st.header("🚘 Gestión de Flota y Categorías")
    tab1, tab2, tab3, tab4 = st.tabs([
        "📋 Ver Flota",
        "➕ Registrar Vehículo",
        "🏷️ Categorías",
        "🔄 Actualizar Estado",
    ])

    with tab1:
        vehiculos = db.table("vehiculos").select("*").execute().data
        categorias = db.table("categorias_vehiculo").select("*").execute().data
        mapa_cat = {c["id_categoria"]: c["nombre_categoria"] for c in categorias}

        if vehiculos:
            tabla_flota = [
                {
                    "Placa": v["placa"],
                    "Categoría": mapa_cat.get(v["id_categoria"], "Sin categoría"),
                    "Marca": v["marca"],
                    "Modelo": v["modelo"],
                    "Año": v["anio"],
                    "Tarifa Diaria (S/)": round(float(v["tarifa_diaria"]), 2),
                    "Estado": v["estado"],
                }
                for v in vehiculos
            ]
            st.dataframe(tabla_flota, use_container_width=True)
        else:
            st.info("No hay vehículos registrados aún.")

    with tab2:
        categorias = db.table("categorias_vehiculo").select("*").execute().data
        if not categorias:
            st.warning("⚠️ Primero registra al menos una categoría en la pestaña 'Categorías'.")
        else:
            with st.form("form_vehiculo", clear_on_submit=True):
                mapa_cat_sel = {
                    f"{c['nombre_categoria']} ({c.get('descripcion') or 'Sin descripción'})": c
                    for c in categorias
                }
                cat_elegida = st.selectbox("Categoría", list(mapa_cat_sel.keys()))
                c1, c2, c3 = st.columns(3)
                with c1:
                    placa = st.text_input("Placa (Ej. ABC-123)")
                with c2:
                    marca = st.text_input("Marca (Ej. Toyota)")
                with c3:
                    modelo = st.text_input("Modelo (Ej. Corolla)")

                c4, c5 = st.columns(2)
                with c4:
                    anio = st.number_input("Año", min_value=1950, max_value=2030, value=2024, step=1)
                with c5:
                    tarifa = st.number_input("Tarifa diaria (S/)", min_value=0.01, value=120.0, step=5.0)

                if st.form_submit_button("Guardar Vehículo"):
                    if not placa.strip() or not marca.strip() or not modelo.strip():
                        st.warning("Completa la placa, marca y modelo.")
                    else:
                        try:
                            cat_obj = mapa_cat_sel[cat_elegida]
                            nuevo_veh = Vehiculo(
                                id_categoria=cat_obj["id_categoria"],
                                placa=placa,
                                marca=marca,
                                modelo=modelo,
                                anio=int(anio),
                                tarifa_diaria=float(tarifa),
                                estado="disponible",
                            )
                            db.table("vehiculos").insert(nuevo_veh.to_dict()).execute()
                            st.success(f"✅ Vehículo [{placa.strip().upper()}] registrado en Supabase.")
                        except Exception as e:
                            st.error(f"❌ No se pudo registrar el vehículo (¿Placa repetida?): {e}")

    with tab3:
        col_c1, col_c2 = st.columns([1, 1.5])
        with col_c1:
            st.subheader("➕ Nueva Categoría")
            with st.form("form_categoria", clear_on_submit=True):
                nombre_cat = st.text_input("Nombre de categoría (Ej. Sedán, SUV, Pickup)")
                desc_cat = st.text_input("Descripción (opcional)")
                if st.form_submit_button("Guardar Categoría"):
                    if not nombre_cat.strip():
                        st.warning("Ingresa el nombre de la categoría.")
                    else:
                        try:
                            nueva_cat = CategoriaVehiculo(
                                nombre_cat.strip(),
                                desc_cat.strip() if desc_cat.strip() else None,
                            )
                            db.table("categorias_vehiculo").insert(nueva_cat.to_dict()).execute()
                            st.success("✅ Categoría guardada.")
                            st.rerun()
                        except Exception as e:
                            st.error(f"❌ Error al guardar categoría: {e}")

        with col_c2:
            st.subheader("📋 Categorías Registradas")
            categorias = db.table("categorias_vehiculo").select("*").execute().data
            if categorias:
                st.dataframe(categorias, use_container_width=True)
            else:
                st.info("No hay categorías registradas.")

    with tab4:
        vehiculos = db.table("vehiculos").select("*").execute().data
        if not vehiculos:
            st.info("No hay vehículos para actualizar.")
        else:
            mapa_veh = {
                f"[{v['placa']}] {v['marca']} {v['modelo']} (Actual: {v['estado']})": v
                for v in vehiculos
            }
            sel_label = st.selectbox("Selecciona el vehículo", list(mapa_veh.keys()))
            veh_sel = mapa_veh[sel_label]
            idx_estado = ESTADOS_VEHICULO.index(veh_sel["estado"]) if veh_sel["estado"] in ESTADOS_VEHICULO else 0
            nuevo_estado = st.selectbox("Nuevo estado", ESTADOS_VEHICULO, index=idx_estado)

            if st.button("Actualizar Estado"):
                try:
                    db.table("vehiculos").update({"estado": nuevo_estado}).eq("id_vehiculo", veh_sel["id_vehiculo"]).execute()
                    st.success(f"✅ Estado de [{veh_sel['placa']}] actualizado a '{nuevo_estado}'.")
                    st.rerun()
                except Exception as e:
                    st.error(f"❌ Error al actualizar estado: {e}")

# ==========================================
# 2. CLIENTES
# ==========================================
elif opcion == "👥 Clientes":
    st.header("👥 Gestión de Clientes")
    col1, col2 = st.columns([1, 2])

    with col1:
        st.subheader("➕ Registrar Cliente")
        with st.form("form_cliente", clear_on_submit=True):
            nombres = st.text_input("Nombres")
            apellidos = st.text_input("Apellidos")
            dni = st.text_input("DNI")
            licencia = st.text_input("Número de licencia")
            telefono = st.text_input("Teléfono (opcional)")
            correo = st.text_input("Correo (opcional)")

            if st.form_submit_button("Guardar Cliente"):
                if not nombres.strip() or not apellidos.strip() or not dni.strip() or not licencia.strip():
                    st.warning("Completa nombres, apellidos, DNI y número de licencia.")
                else:
                    try:
                        nuevo_cli = Cliente(
                            nombres=nombres,
                            apellidos=apellidos,
                            dni=dni,
                            numero_licencia=licencia,
                            telefono=telefono if telefono.strip() else None,
                            correo=correo if correo.strip() else None,
                        )
                        db.table("clientes").insert(nuevo_cli.to_dict()).execute()
                        st.success("✅ Cliente registrado en Supabase.")
                        st.rerun()
                    except Exception as e:
                        st.error(f"❌ No se pudo registrar el cliente (¿DNI repetido?): {e}")

    with col2:
        st.subheader("📋 Lista de Clientes")
        clientes = db.table("clientes").select("*").execute().data
        if clientes:
            st.dataframe(clientes, use_container_width=True)
        else:
            st.info("No hay clientes registrados.")

# ==========================================
# 3. MANTENIMIENTOS
# ==========================================
elif opcion == "🛠️ Mantenimientos":
    st.header("🛠️ Registro y Consulta de Mantenimientos")
    vehiculos = db.table("vehiculos").select("*").execute().data
    mapa_veh_id = {v["id_vehiculo"]: f"[{v['placa']}] {v['marca']} {v['modelo']}" for v in vehiculos}

    col1, col2 = st.columns([1, 1.5])
    with col1:
        st.subheader("➕ Registrar Mantenimiento")
        if not vehiculos:
            st.warning("⚠️ Registra primero un vehículo.")
        else:
            with st.form("form_mantenimiento", clear_on_submit=True):
                opciones_v = {f"[{v['placa']}] {v['marca']} {v['modelo']} ({v['estado']})": v for v in vehiculos}
                veh_elegido = st.selectbox("Vehículo", list(opciones_v.keys()))
                descripcion = st.text_input("Descripción del mantenimiento")
                costo = st.number_input("Costo (S/)", min_value=0.0, value=0.0, step=10.0)
                fecha_mant = st.date_input("Fecha del mantenimiento", value=date.today())
                poner_en_mant = st.checkbox("Marcar vehículo en estado 'mantenimiento'", value=True)

                if st.form_submit_button("Guardar Mantenimiento"):
                    if not descripcion.strip():
                        st.warning("Ingresa la descripción del mantenimiento.")
                    else:
                        try:
                            veh_obj = opciones_v[veh_elegido]
                            mant = Mantenimiento(
                                id_vehiculo=veh_obj["id_vehiculo"],
                                descripcion=descripcion,
                                costo=float(costo),
                                fecha=fecha_mant,
                            )
                            db.table("mantenimientos").insert(mant.to_dict()).execute()

                            if poner_en_mant:
                                db.table("vehiculos").update({"estado": "mantenimiento"}).eq("id_vehiculo", veh_obj["id_vehiculo"]).execute()

                            st.success("✅ Mantenimiento registrado en Supabase.")
                            st.rerun()
                        except Exception as e:
                            st.error(f"❌ Error al registrar mantenimiento: {e}")

    with col2:
        st.subheader("📋 Historial de Mantenimientos")
        mantenimientos = db.table("mantenimientos").select("*").execute().data
        if mantenimientos:
            tabla_mant = [
                {
                    "Fecha": m["fecha"],
                    "Vehículo": mapa_veh_id.get(m["id_vehiculo"], m["id_vehiculo"]),
                    "Descripción": m["descripcion"],
                    "Costo (S/)": round(float(m["costo"]), 2),
                }
                for m in mantenimientos
            ]
            st.dataframe(tabla_mant, use_container_width=True)
        else:
            st.info("No hay mantenimientos registrados.")

# ==========================================
# 4. NUEVO ALQUILER
# ==========================================
elif opcion == "📄 Nuevo Alquiler":
    st.header("📄 Registrar Nuevo Alquiler")

    clientes = db.table("clientes").select("*").execute().data
    vehiculos = db.table("vehiculos").select("*").neq("estado", "mantenimiento").execute().data

    if not clientes or not vehiculos:
        st.warning("⚠️ Necesitas al menos 1 cliente y 1 vehículo que no esté en mantenimiento.")
    else:
        c1, c2 = st.columns(2)
        with c1:
            mapa_cli = {
                f"{c['nombres']} {c['apellidos']} (DNI: {c['dni']} - Lic: {c['numero_licencia']})": c
                for c in clientes
            }
            cliente_sel = mapa_cli[st.selectbox("Cliente", list(mapa_cli.keys()))]

        with c2:
            mapa_veh = {
                f"[{v['placa']}] {v['marca']} {v['modelo']} - S/{float(v['tarifa_diaria']):.2f}/día ({v['estado']})": v
                for v in vehiculos
            }
            vehiculo_sel = mapa_veh[st.selectbox("Vehículo", list(mapa_veh.keys()))]

        f1, f2, f3 = st.columns(3)
        with f1:
            fecha_inicio = st.date_input("Fecha de inicio", value=date.today())
        with f2:
            fecha_fin = st.date_input("Fecha de fin", value=date.today() + timedelta(days=1))
        with f3:
            garantia = st.number_input("Depósito de garantía (S/)", min_value=0.0, value=0.0, step=20.0)

        if fecha_fin <= fecha_inicio:
            st.error("❌ La fecha de fin debe ser posterior a la fecha de inicio.")
        else:
            dias = (fecha_fin - fecha_inicio).days
            tarifa_diaria = float(vehiculo_sel["tarifa_diaria"])
            subtotal_alquiler = round(dias * tarifa_diaria, 2)

            m1, m2, m3 = st.columns(3)
            m1.metric("Días de Alquiler", dias)
            m2.metric("Subtotal Alquiler", f"S/ {subtotal_alquiler:.2f}")
            m3.metric("Depósito Garantía", f"S/ {garantia:.2f}")

            registrar_pago_ahora = st.checkbox("Registrar pago del alquiler ahora", value=True)
            metodo_pago = None
            if registrar_pago_ahora:
                metodo_pago = st.selectbox("Método de pago", METODOS_PAGO)

            if st.button("✅ Confirmar Alquiler", type="primary"):
                try:
                    nuevo_alq = Alquiler(
                        id_cliente=cliente_sel["id_cliente"],
                        id_vehiculo=vehiculo_sel["id_vehiculo"],
                        fecha_inicio=fecha_inicio,
                        fecha_fin=fecha_fin,
                        tarifa_diaria=tarifa_diaria,
                        deposito_garantia=float(garantia),
                        penalidad=0.0,
                        estado="reservado",
                    )
                    res = db.table("alquileres").insert(nuevo_alq.to_dict()).execute()
                    alquiler_creado = res.data[0]

                    if registrar_pago_ahora and metodo_pago:
                        pago_alq = Pago(
                            id_alquiler=alquiler_creado["id_alquiler"],
                            monto=subtotal_alquiler,
                            tipo_pago="alquiler",
                            metodo_pago=metodo_pago,
                        )
                        db.table("pagos").insert(pago_alq.to_dict()).execute()

                    st.success(
                        f"🎉 Alquiler registrado para [{vehiculo_sel['placa']}] "
                        f"del {fecha_inicio} al {fecha_fin} ({dias} días) por S/ {subtotal_alquiler:.2f}."
                    )
                    st.balloons()
                except Exception as e:
                    st.error(f"❌ No se pudo registrar el alquiler (¿fechas superpuestas con otra reserva activa?): {e}")

# ==========================================
# 5. PAGOS Y ALQUILERES
# ==========================================
elif opcion == "💳 Pagos y Alquileres":
    st.header("💳 Alquileres Registrados y Registro de Pagos")

    alquileres = db.table("alquileres").select("*").execute().data
    clientes = db.table("clientes").select("*").execute().data
    vehiculos = db.table("vehiculos").select("*").execute().data

    mapa_cli = {c["id_cliente"]: f"{c['nombres']} {c['apellidos']} ({c['dni']})" for c in clientes}
    mapa_veh = {v["id_vehiculo"]: f"[{v['placa']}] {v['marca']} {v['modelo']}" for v in vehiculos}

    if not alquileres:
        st.info("No hay alquileres registrados aún.")
    else:
        st.subheader("📋 Listado de Alquileres")
        tabla_alq = [
            {
                "ID": str(a["id_alquiler"])[:8],
                "Cliente": mapa_cli.get(a["id_cliente"], a["id_cliente"]),
                "Vehículo": mapa_veh.get(a["id_vehiculo"], a["id_vehiculo"]),
                "Inicio": a["fecha_inicio"],
                "Fin": a["fecha_fin"],
                "Tarifa (S/)": round(float(a["tarifa_diaria"]), 2),
                "Garantía (S/)": round(float(a.get("deposito_garantia") or 0.0), 2),
                "Penalidad (S/)": round(float(a.get("penalidad") or 0.0), 2),
                "Estado": a["estado"],
            }
            for a in alquileres
        ]
        st.dataframe(tabla_alq, use_container_width=True)

        st.divider()
        st.subheader("➕ Registrar Pago")

        mapa_alq_sel = {
            f"{str(a['id_alquiler'])[:8]}... | {mapa_veh.get(a['id_vehiculo'], a['id_vehiculo'])} | "
            f"{a['fecha_inicio']} -> {a['fecha_fin']} ({a['estado']})": a
            for a in alquileres
        }

        with st.form("form_pago", clear_on_submit=True):
            alq_elegido = st.selectbox("Selecciona el alquiler", list(mapa_alq_sel.keys()))
            c1, c2, c3 = st.columns(3)
            with c1:
                tipo_pago = st.selectbox("Tipo de pago", TIPOS_PAGO)
            with c2:
                metodo_pago = st.selectbox("Método de pago", METODOS_PAGO)
            with c3:
                monto_pago = st.number_input("Monto (S/)", min_value=0.01, value=50.0, step=10.0)

            if st.form_submit_button("Registrar Pago"):
                try:
                    alq_obj = mapa_alq_sel[alq_elegido]
                    pago = Pago(
                        id_alquiler=alq_obj["id_alquiler"],
                        monto=float(monto_pago),
                        tipo_pago=tipo_pago,
                        metodo_pago=metodo_pago,
                    )
                    db.table("pagos").insert(pago.to_dict()).execute()
                    st.success("✅ Pago registrado en Supabase.")
                except Exception as e:
                    st.error(f"❌ Error al registrar pago: {e}")

# ==========================================
# 6. RENTABILIDAD POR VEHÍCULO
# ==========================================
elif opcion == "📈 Rentabilidad":
    st.header("📈 Rentabilidad por Vehículo")

    try:
        filas = db.table("rentabilidad_vehiculos").select("*").execute().data
    except Exception as e:
        st.error(f"❌ Error al consultar la vista 'rentabilidad_vehiculos': {e}")
        filas = []

    if not filas:
        st.info("No hay datos de rentabilidad disponibles.")
    else:
        total_ingresos = round(sum(float(r.get("ingresos") or 0.0) for r in filas), 2)
        total_mant = round(sum(float(r.get("gastos_mantenimiento") or 0.0) for r in filas), 2)
        total_ganancia = round(sum(float(r.get("ganancia_operativa") or 0.0) for r in filas), 2)

        k1, k2, k3 = st.columns(3)
        k1.metric("Ingresos Totales", f"S/ {total_ingresos:.2f}")
        k2.metric("Gastos de Mantenimiento", f"S/ {total_mant:.2f}")
        k3.metric("Ganancia Operativa", f"S/ {total_ganancia:.2f}")

        st.divider()

        tabla_rent = [
            {
                "Placa": r["placa"],
                "Vehículo": f"{r['marca']} {r['modelo']}",
                "Ingresos (S/)": round(float(r.get("ingresos") or 0.0), 2),
                "Gastos Mant. (S/)": round(float(r.get("gastos_mantenimiento") or 0.0), 2),
                "Ganancia Operativa (S/)": round(float(r.get("ganancia_operativa") or 0.0), 2),
            }
            for r in filas
        ]

        col_t, col_g = st.columns([1.3, 1])
        with col_t:
            st.dataframe(tabla_rent, use_container_width=True)
        with col_g:
            datos_grafico = {fila["Placa"]: fila["Ganancia Operativa (S/)"] for fila in tabla_rent}
            st.bar_chart(datos_grafico)