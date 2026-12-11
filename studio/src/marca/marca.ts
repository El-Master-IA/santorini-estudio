import { loadFont as cargarTitulo } from "@remotion/google-fonts/Montserrat";
import { loadFont as cargarTexto } from "@remotion/google-fonts/Urbanist";
import { loadFont as cargarMono } from "@remotion/google-fonts/JetBrainsMono";
import datos from "./marca.json";

/**
 * Marca de Santorini. Los valores salen de santorinitienda.com (ver `origen` en marca.json) y de
 * `tokens-santorini.json`; si Santorini entrega un manual, se actualizan los dos archivos.
 * Montserrat también en cursiva, para acentos editoriales.
 */
const titulo = cargarTitulo("normal", { weights: ["600", "700", "800", "900"], subsets: ["latin", "latin-ext"] });
cargarTitulo("italic", { weights: ["600", "700"], subsets: ["latin", "latin-ext"] });
const texto = cargarTexto("normal", { weights: ["400", "500", "600", "700"], subsets: ["latin", "latin-ext"] });
const mono = cargarMono("normal", { weights: ["400", "600"], subsets: ["latin"] });

export const marca = {
  ...datos,
  fuenteTitulo: titulo.fontFamily,
  fuenteTexto: texto.fontFamily,
  fuenteMono: mono.fontFamily,
};

export type Marca = typeof marca;
