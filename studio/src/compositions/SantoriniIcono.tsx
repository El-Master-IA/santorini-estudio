import { AbsoluteFill, Img, staticFile } from "remotion";
import { marca } from "../marca/marca";

/**
 * Ícono del plugin (.claude-plugin/icon.png): el símbolo oficial de Santorini sobre el ciruela de marca, sin redibujarlo
 * (reglas de marca.json). El símbolo viene en 400 px y se usa a su tamaño nativo para no pixelarlo.
 * Se genera con: cd studio && npx remotion still src/index.ts Santorini-Icono-cuadrado ../.claude-plugin/icon.png
 * No es una pieza: un solo cuadro quieto.
 */
export const SantoriniIcono: React.FC = () => (
  <AbsoluteFill style={{ background: marca.colores.fondo, alignItems: "center", justifyContent: "center" }}>
    <Img src={staticFile(marca.logos.simbolo)} style={{ width: 400, height: 400 }} />
  </AbsoluteFill>
);
