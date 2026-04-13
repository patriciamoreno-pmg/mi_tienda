# reports/generador_reportes.py

import pandas as pd
from tkinter import filedialog, messagebox
from db.dao_cliente import ClienteDAO
from db.dao_producto import ProductoDAO
from db.dao_vendedor import VendedorDAO
from db.dao_factura import FacturaDAO


class GeneradorReportes:

    # ===================================================================
    #   REPORTE DE CLIENTES
    # ===================================================================
    @staticmethod
    def exportar_clientes():
        datos = ClienteDAO.listar()
        columnas = ["ID", "Nombre", "Apellido", "Teléfono", "Correo"]

        df = pd.DataFrame(datos, columns=columnas)

        archivo = filedialog.asksaveasfilename(
            title="Guardar reporte de clientes",
            defaultextension=".xlsx",
            filetypes=[("Excel", "*.xlsx"), ("CSV", "*.csv")]
        )

        if archivo:
            if archivo.endswith(".xlsx"):
                df.to_excel(archivo, index=False)
            else:
                df.to_csv(archivo, index=False)

            messagebox.showinfo("Reporte", "Reporte de clientes generado con éxito.")

    # ===================================================================
    #   REPORTE DE PRODUCTOS
    # ===================================================================
    @staticmethod
    def exportar_productos():
        datos = ProductoDAO.listar()
        columnas = ["ID", "Nombre", "Precio", "Stock"]
        df = pd.DataFrame(datos, columns=columnas)

        archivo = filedialog.asksaveasfilename(
            title="Guardar reporte de productos",
            defaultextension=".xlsx",
            filetypes=[("Excel", "*.xlsx"), ("CSV", "*.csv")]
        )

        if archivo:
            if archivo.endswith(".xlsx"):
                df.to_excel(archivo, index=False)
            else:
                df.to_csv(archivo, index=False)

            messagebox.showinfo("Reporte", "Reporte de productos generado con éxito.")

    # ===================================================================
    #   REPORTE DE VENDEDORES
    # ===================================================================
    @staticmethod
    def exportar_vendedores():
        datos = VendedorDAO.listar()
        columnas = ["ID", "Nombre", "Apellido", "Usuario"]
        df = pd.DataFrame(datos, columns=columnas)

        archivo = filedialog.asksaveasfilename(
            title="Guardar reporte de vendedores",
            defaultextension=".xlsx",
            filetypes=[("Excel", "*.xlsx"), ("CSV", "*.csv")]
        )

        if archivo:
            if archivo.endswith(".xlsx"):
                df.to_excel(archivo, index=False)
            else:
                df.to_csv(archivo, index=False)

            messagebox.showinfo("Reporte", "Reporte de vendedores generado con éxito.")

    # ===================================================================
    #   REPORTE DE FACTURAS (Resumido)
    # ===================================================================
    @staticmethod
    def exportar_facturas():
        # Este reporte se obtiene directamente con SQL JOIN desde el DAO
        try:
            # Consulta manual: puedes incluirla en DAO si quieres
            from db.conexion import get_connection
            conn = get_connection()
            cur = conn.cursor()
            cur.execute("""
                SELECT f.id, c.nombre, c.apellido, v.nombre, v.apellido, f.fecha, f.total
                FROM facturas f
                JOIN clientes c ON f.cliente_id = c.id
                JOIN vendedores v ON f.vendedor_id = v.id
            """)
            datos = cur.fetchall()
            cur.close()
            conn.close()

            columnas = ["ID", "Cliente Nombre", "Cliente Apellido",
                        "Vendedor Nombre", "Vendedor Apellido",
                        "Fecha", "Total"]

            df = pd.DataFrame(datos, columns=columnas)

            archivo = filedialog.asksaveasfilename(
                title="Guardar reporte de facturas",
                defaultextension=".xlsx",
                filetypes=[("Excel", "*.xlsx"), ("CSV", "*.csv")]
            )

            if archivo:
                if archivo.endswith(".xlsx"):
                    df.to_excel(archivo, index=False)
                else:
                    df.to_csv(archivo, index=False)

                messagebox.showinfo("Reporte", "Reporte de facturas generado con éxito.")

        except Exception as e:
            messagebox.showerror("Error", f"No se pudo generar el reporte.\n{e}")
