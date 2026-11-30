// Agrupa los JSON migrados en un solo objeto
import seo from "./paginas/seo.json";
import fb from "./paginas/facebook-ads.json";
import g from "./paginas/google-ads.json";
import dw from "./paginas/diseno-web.json";
import sn from "./paginas/sobre-nosotros.json";
import tu from "./paginas/terminos-de-uso.json";
import pp from "./paginas/politicas-de-privacidad.json";
const paginas: Record<string, any> = { seo, "facebook-ads": fb, "google-ads": g, "diseno-web": dw, "sobre-nosotros": sn, "terminos-de-uso": tu, "politicas-de-privacidad": pp };
export default paginas;
