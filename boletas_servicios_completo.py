import wx
import datetime

class BoletasApp(wx.Frame):
    def __init__(self):
        super().__init__(parent=None, title="Boletas de Servicios", size=(420, 470))
        panel = wx.Panel(self)

        # --- Campos de entrada ---
        wx.StaticText(panel, label="Servicio (ej: Luz):", pos=(20, 20))
        self.txt_servicio = wx.TextCtrl(panel, pos=(180, 20), size=(200, -1))

        wx.StaticText(panel, label="Importe ($):", pos=(20, 60))
        self.txt_importe = wx.TextCtrl(panel, pos=(180, 60), size=(200, -1))

        # --- Lista de servicios ---
        self.lista = wx.ListBox(panel, pos=(20, 120), size=(360, 160))

        # --- Botones principales ---
        btn_agregar = wx.Button(panel, label="Agregar", pos=(20, 90))
        btn_editar = wx.Button(panel, label="Editar seleccionado", pos=(120, 90))
        btn_eliminar = wx.Button(panel, label="Eliminar seleccionado", pos=(270, 90))

        btn_calcular = wx.Button(panel, label="Calcular Total", pos=(20, 300))
        btn_guardar = wx.Button(panel, label="Guardar en TXT", pos=(180, 300))
        btn_salir = wx.Button(panel, label="Salir", pos=(310, 300))

        # --- Etiquetas de resultados ---
        self.lbl_total = wx.StaticText(panel, label="Total: $0.00", pos=(20, 350))
        self.lbl_mitad = wx.StaticText(panel, label="Mitad: $0.00", pos=(20, 380))

        # --- Eventos ---
        btn_agregar.Bind(wx.EVT_BUTTON, self.agregar_servicio)
        btn_editar.Bind(wx.EVT_BUTTON, self.editar_servicio)
        btn_eliminar.Bind(wx.EVT_BUTTON, self.eliminar_servicio)
        btn_calcular.Bind(wx.EVT_BUTTON, self.calcular_total)
        btn_guardar.Bind(wx.EVT_BUTTON, self.guardar_txt)
        btn_salir.Bind(wx.EVT_BUTTON, self.cerrar_app)

        # --- Lista interna ---
        self.servicios = []

        self.Centre()
        self.Show()

    def agregar_servicio(self, event):
        servicio = self.txt_servicio.GetValue().strip()
        importe_texto = self.txt_importe.GetValue().strip()

        if not servicio or not importe_texto:
            wx.MessageBox("Por favor ingrese el servicio y el importe.", "Error", wx.OK | wx.ICON_ERROR)
            return

        try:
            importe = float(importe_texto)
        except ValueError:
            wx.MessageBox("El importe debe ser un número válido.", "Error", wx.OK | wx.ICON_ERROR)
            return

        self.servicios.append((servicio, importe))
        self.actualizar_lista()
        self.txt_servicio.SetValue("")
        self.txt_importe.SetValue("")
        self.txt_servicio.SetFocus()

    def editar_servicio(self, event):
        seleccion = self.lista.GetSelection()
        if seleccion == wx.NOT_FOUND:
            wx.MessageBox("Seleccione un servicio para editar.", "Aviso", wx.OK | wx.ICON_INFORMATION)
            return

        servicio_actual, importe_actual = self.servicios[seleccion]

        # Diálogo simple de edición
        dlg = wx.TextEntryDialog(self, f"Editar servicio (actual: {servicio_actual})", "Editar Servicio", servicio_actual)
        if dlg.ShowModal() == wx.ID_OK:
            nuevo_servicio = dlg.GetValue().strip() or servicio_actual
        else:
            dlg.Destroy()
            return
        dlg.Destroy()

        dlg2 = wx.TextEntryDialog(self, f"Editar importe (actual: {importe_actual})", "Editar Importe", str(importe_actual))
        if dlg2.ShowModal() == wx.ID_OK:
            try:
                nuevo_importe = float(dlg2.GetValue().strip())
            except ValueError:
                wx.MessageBox("El importe debe ser un número válido.", "Error", wx.OK | wx.ICON_ERROR)
                dlg2.Destroy()
                return
        else:
            dlg2.Destroy()
            return
        dlg2.Destroy()

        self.servicios[seleccion] = (nuevo_servicio, nuevo_importe)
        self.actualizar_lista()

    def eliminar_servicio(self, event):
        seleccion = self.lista.GetSelection()
        if seleccion == wx.NOT_FOUND:
            wx.MessageBox("Seleccione un servicio para eliminar.", "Aviso", wx.OK | wx.ICON_INFORMATION)
            return

        servicio, importe = self.servicios[seleccion]
        confirm = wx.MessageBox(f"¿Eliminar {servicio} (${importe:.2f})?", "Confirmar", wx.YES_NO | wx.NO_DEFAULT | wx.ICON_QUESTION)
        if confirm == wx.YES:
            del self.servicios[seleccion]
            self.actualizar_lista()

    def calcular_total(self, event):
        if not self.servicios:
            wx.MessageBox("No hay servicios cargados.", "Aviso", wx.OK | wx.ICON_INFORMATION)
            return

        total = sum(importe for _, importe in self.servicios)
        mitad = total / 2
        self.lbl_total.SetLabel(f"Total: ${total:.2f}")
        self.lbl_mitad.SetLabel(f"Mitad: ${mitad:.2f}")

    def guardar_txt(self, event):
        if not self.servicios:
            wx.MessageBox("No hay servicios cargados para guardar.", "Aviso", wx.OK | wx.ICON_INFORMATION)
            return

        total = sum(importe for _, importe in self.servicios)
        mitad = total / 2
        fecha = datetime.date.today().strftime("%d/%m/%Y")

        with open("boletas.txt", "a", encoding="utf-8") as f:
            f.write(f"\n--- Boletas del {fecha} ---\n")
            for servicio, importe in self.servicios:
                f.write(f"{servicio}: ${importe:.2f}\n")
            f.write(f"Total: ${total:.2f}\nMitad: ${mitad:.2f}\n")

        wx.MessageBox("Datos guardados en boletas.txt", "Éxito", wx.OK | wx.ICON_INFORMATION)

    def cerrar_app(self, event):
        self.Close()

    def actualizar_lista(self):
        self.lista.Clear()
        for servicio, importe in self.servicios:
            self.lista.Append(f"{servicio}: ${importe:.2f}")

if __name__ == "__main__":
    app = wx.App(False)
    frame = BoletasApp()
    app.MainLoop()
