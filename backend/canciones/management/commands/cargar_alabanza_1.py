from django.core.management.base import BaseCommand
from canciones.models import Alabanza

ALABANZAS = [
    {
        "titulo": "Prometiste Regresar",
        "categoria": "especial",
        "tonalidad": "G",
        "letra_acordes": """INTRO: [G] [D] [C] [G] [Am] [D] [G]

1. [G]Hoy estamos en tu Templo la Iglesia reunida a can[D]tar
A expre[Am]sar en este canto la alegría, la esperan[D]za y la [G]fe
A de[D]cirte que te amamos por ha[G]bernos resca[G7]tado Tú del [C]mal [Am]
Sufriste [G]Tú por [Em]mí, moriste [G]Tú por mí ja[Am]más lo olvida[D]ré

CORO:
Prome[G]tiste regre[D]sar te espe[C]ramos hoy Se[G]ñor
En las [D]nubes volve[C]rá todo [G]ojo le ve[Am]rá y alaba[D]rán su Nom[G]bre

2. Cuando suene la trompeta y en el cielo aparezca el Señor
Y los muertos resuciten elevándose a los cielos a reinar
Los que viven se transformen a la imagen tan gloriosa de Jesús
Que dicha será estar al lado del que amé porque Él me amó a mí""",
    },
    {
        "titulo": "Maravilloso Evento",
        "categoria": "especial",
        "tonalidad": "G",
        "letra_acordes": """1. [G]Maravilloso evento será aquel día cuando Cristo [D]venga
Se abri[Am]rán los cielos y el Hijo del Hombre [D]aparece[C]rá [G]
Ese [G7]rostro ben[C]dito que ha [Am]sido oculto al mundo entero
Ese [G]día glo[Em]rioso yo [Am]le ve[D]ré, tú le ve[G]rás

CORO:
Hoy le [G7]veo ve[C]nir con mi[D]llares de [Bm]Ánge[Em]les
Oh qué her[Am]moso suena esa bella trom[D]peta que [C]brilla a[G]hí
Como resu[G7]citan, [C]como se le[Am]vantan [D] [Bm] [Em]
Yo tam[Am]bién me i[D]ré, yo también me iré... [C]porque esa es mi [G]fe

2. El mundo no entiende que hay un solo Dios y que está por venir
Escapa mi hermano acude a Cristo que Él viene ya
Si el mundo te dice que eres un necio, aunque lo digan te salvarás
Si has sembrado con llanto con regocijo segarás""",
    },
    {
        "titulo": "Sí Vale la Pena",
        "categoria": "especial",
        "tonalidad": "G",
        "letra_acordes": """INTRO: [G] [C] [G] [G7] [C] [D] [C] [G] [C] [G] [F] [F#] [G]

1. [G]Sí, vale la [Em]pena,
Se[C]guir ade[Am]lante mi[D]rando a Je[C]sús
[G]Él ha prome[Em]tido,
Es[C]tar con no[Am]sotros [D]hasta el [C]fin...

CORO:
Si [G]Cristo anda conmigo, no temeré,
Si [Em]Él me guarda, seguro estaré
En la an[C]gustia conmigo esta[Am]rá,
Nada ni [C]nadie me aparta[Am]rá de su a[D]mor. [C]
Aun[G]que por fuego me toque pasar,
No [Em]he de quemarme, Él me ha de salvar
Si por las [C]aguas tengo que cru[Am]zar,
Dios mi buen [C]Dios, no me [D]abandona[G]rá.

2. Sí, vale la pena
Dejarlo todo por servir a Dios
Él dará recompensa y gloria eterna
A los que le sirvan...

INTERLUDIO: [G] [Em] [C] [Am] [C] [Am] [D]""",
    },
    {
        "titulo": "Volaré",
        "categoria": "especial",
        "tonalidad": "G",
        "letra_acordes": """INTRO: [C] [G] [Em] [Am] [D] [G] [G7]

1. [G]Vola[G7]ré, vola[C]ré [Am]
Estoy se[G]guro hermanos [D]míos que vola[G]ré
Sí lo [G7]sé, lo sé [C]muy [Am]bien [G]
Que un [G]día junto a [D]Cristo vola[G]ré

CORO:
Yo las [G7]nubes pasa[C]ré [G]
Las es[D]trellas cruzaré
Por[G]que un día volaré
Ese [G7]sol he de cru[C]zar
No en u[G]na nave espa[Em]cial
Porque un [Am]día he de vo[D]lar
Gloria a [C]Dios voy a vo[G]lar.

2. Solo espero el final,
Estoy seguro hermanos míos que he de volar
Volaré, volaré
Si te preparas hermanos míos
Lo harás también.""",
    },
    {
        "titulo": "El Mercado",
        "categoria": "especial",
        "tonalidad": "G",
        "letra_acordes": """1. El mer[G]cado está va[G7]cío, su tra[C]bajo ya ce[Am]só
El mar[G]tillo del obre[D]ro su bullicio ya pa[C]ró
Los que [G7]siembran en los [C]campos termi[Am]naron su labor
Todo a[G]quí está en sus[D]penso, el retorno de Je[C]sús.

CORO:
Sí, el [G]Rey está vol[G7]viendo, el [C]Rey está vol[Am]viendo [G]
La trom[D]peta está so[C]nando y mi nombre va a llamar
Sí, el [Am]Rey está vol[G]viendo, el [G7]Rey está vol[C]viendo
¡Ale[D]luya! Él nos [G]viene a bus[C]car.

2. Los vagones de un tren sin guía cruzan calles y ciudad
Los aviones sin pilotos vuelan a la destrucción
La ciudad está desierta, en silencio se quedó
Hoy las últimas noticias, Jesucristo ya volvió.

3. Multitudes van subiendo, oigo un coro celestial
Todo el cielo se está abriendo, Cristo aparecerá
Como el son de muchas aguas, hoy le oímos resonar
¡Aleluya! al Cordero, ya nos vamos al hogar.""",
    },
    {
        "titulo": "Te Mereces Toda Gloria",
        "categoria": "especial",
        "tonalidad": "G",
        "letra_acordes": """INTRO: [G] [D] [C] [G]

1. [G]Hoy he venido a tus [D]plantas, mas no a pe[C]dirte nada Se[G]ñor, [D]
Mi cora[G]zón está la[D]tiendo muy fuerte[C]mente y es por [G]ti,
Todo mi [C]ser se estre[G]mece al compren[D]der tu gran a[G]mor,
De qué [E]modo podré pa[Am]gar, si cada [D]vez te debo [D7]más.

CORO:
[G]Tú, te mereces toda [D]gloria, te mereces ala[G]banza cada día oh Se[D]ñor, sí mi Señor,
yo con fer[G]vor he de ala[D]barte con pa[C]sión he de ser[G]virte, mientras tenga vida en mí,
Soy tan fe[D]liz, soy tan fe[D7]liz.

INTERLUDIO: [G] [D] [C] [G]

2. Eres la razón de mi alegría, mi pleno gozo lo tengo en ti.
Recibe en tu trono esta alabanza, como una ofrenda de gratitud.
No tengo Señor que ofrecerte, todo es tuyo, mi vida también,
De qué modo podré pagar, si cada vez te debo más.

Re[C]cibe mi [G]canto Se[Am]ñor, esta ofrenda de a[F]mor y devoción

CORO (Sube a La):
[A]Tú, te mereces toda [E]gloria, te mereces ala[D]banza cada día oh Se[A]ñor, sí mi Se[E]ñor,
yo con fer[A]vor he de ala[E]barte con pa[D]sión he de ser[A]virte, mientras tenga vida en mí,
Soy tan fe[E]liz, soy tan fe[E7]liz.
[A]SOY TAN FE[D]LIZ, [A] [D] [A]""",
    },
    {
        "titulo": "Desciende",
        "categoria": "especial",
        "tonalidad": "G",
        "letra_acordes": """INTRO: [G] [G7] [C] [D] [G] [C] [D] [C] [G]

1. [G]Cómo puedo expli[Bm]car lo que sin[C]tieron unos hombres tiempo a[G]trás
Cómo puedo expli[C]car lo que sintieron cuando se dieron [G]cuenta
Que hablaban en [G]lenguas, [G7]que hablaban en [D]lenguas
Que la pro[G]mesa de Je[Em]sús se había cum[C]plido
Y el Es[G]píritu [G7]Santo ha[Am]bía descen[D]dido [C]
Y que esta[G]ría con no[Em]sotros hasta el fin
Y hoy es[Am]tá a[D]quí, y hoy es[G]tá a[G7]quí

CORO:
Des[C]ciende, des[G]ciende como lenguas de [D]fuego, como carbón ar[G]diente [G7]
Como Isa[C]ías unge mis [G]labios
Para de[D]cirle a la [G]gente que Tú es[G7]tás pre[Am]sente [D]
Des[C]ciende, des[G]ciende [Em]como lenguas de [C]fuego, como carbón ar[G]diente

2. Hoy puedo saber lo que se siente cuando está su presencia
Es tan especial que explicarlo con mis palabras cuesta
Pues todo lo cambia, todo lo llena
Suceden cosas que parecen extrañas
Los hombres hablan lenguas, los enfermos sanan
Y esa promesa permanece fiel aún y hoy está aquí, y hoy está aquí""",
    },
    {
        "titulo": "Mora en Mi Vida",
        "categoria": "especial",
        "tonalidad": "G",
        "letra_acordes": """INTRO: [G] [C] [G] (x3) [C] [D] [G] [C] [G]

1. [G]Hoy te siento Se[D]ñor [C]muy dentro de mi [D]vida [G]
Y no puedo de[C]jar de sentirte otra [G]vez [C]mientras tenga yo [G]vida
Porque grande [D]es, es el po[C]der que re[G]bosa en mi [C]cora[G]zón
Y con Él me haces [D]ver que no vuelva a ca[C]er, Tú me cuidas Se[G]ñor. [G7]

CORO:
Grande [C]precio pa[D]gaste en esa [C]cruz, por mí un [G]día [G7]
Con tu [C]sangre la[D]vaste, con tus [C]llagas curaste mis he[D]ridas
Cómo he [C]de pensar en quererte sol[G]tar si Tú me guías [G7]
Porque [D]eres mi razón de vi[C]vir es por eso que te quiero decir
Mora en mi [C]vida. [G] [C] [G]

INTERLUDIO: [C] [D] [G] [C] [G] (x2)

2. Reconozco Señor que tu amor garantiza
paz y seguridad que no podía hallar pues no te conocía
y a mi encuentro hoy llegaste Tú, me cubriste en tu manto de amor
me compraste Señor con la sangre que hoy lava mi corazón.

FINAL: [C] [D] [G] [C] [G] (x2)""",
    },
    {
        "titulo": "Tócame Ya",
        "categoria": "especial",
        "tonalidad": "G",
        "letra_acordes": """1. [G]Cuánto tiempo ha pa[Em]sado [D]
Desde la [C]última [Am]vez que me tocaste
[G]Cuánto tiempo ha transcu[Em]rrido
Mi alma [Am]sufre cuando [C]Tú no estás con[D]migo
Yo sé [Bm]bien, reconozco es culpa [Em]mía
Vuelve te [C]ruego, [Am]llena mi [D]vida.

CORO:
[G]Tócame ya Es[Em]píritu Santo
[C]Tócame [Am]ya te he extra[D]ñado tanto
[G]Hoy me doy cuenta que sin [Em]Ti no tengo nada
Pues tu pre[C]sencia [Am]llena mi [D]alma

2. Espíritu Santo te siento ahora
Tu presencia me estremece y me toca
Espíritu Santo te siento ahora
Mi congoja y mi lamento me abandonan
Vuelve a mí el gozo ya perdido
Vuelvo a tus dones, me siento vivo""",
    },
    {
        "titulo": "Abre Hoy Tu Corazón",
        "categoria": "especial",
        "tonalidad": "G",
        "letra_acordes": """INTRO: [G] [C] [Cm] [G] [Gm] [Am] [D] [G] [C] [G]

1. [G]Abre hoy tu cora[C]zón, [D]deja a Dios hablar con[G]tigo, [D] [Em]
Porque [D]dices se termi[C]nó, hasta aquí llego yo,
El ene[G]migo me ha ven[C]cido. [G]
Pon a[C]hora toda tu [D]Fe, en Je[G]sús de Naza[D]ret, [Em]
Y en[D]trégale esa [C]lucha, ven a[D]hora y escucha, nuestro [G]Dios está aquí.

CORO:
[G]Pasa esa prueba cantando al Señor,
En [Em]medio de la angustia exalta a tu Dios,
Pasa por el [Am]horno y el cri[C]sol, el [D]fuego no te quemará.
[G]Él es el Dios que te cuida y te guarda, [Em]derriba enemigos, guarda tu alma
Si en la [Am]cueva del león tú estás,
Él es el Le[D]ón de la [C]Tribu de Ju[D]dá. [G]

INTERLUDIO: [G] [D] [Em] [Dm] [G] [C] [Bm] [Em] [Am] [D] [G] [C] [G]

2. Ya no dudes más de Él, el Señor está contigo,
Si tu carga Él llevó, entrégale tu corazón,
Que la victoria está contigo.
Pon ahora toda tu Fe, en Jesús de Nazaret,
Y entrégale esa lucha, ven ahora y escucha,
Nuestro Dios está aquí.

(Sube a La):
Pasa por el [Bm]horno y el cri[E]sol, el fuego no te quemará.
[A]Él es el Dios que te cuida y te guarda, [F#m]derriba enemigos, guarda tu alma
Si en la [Bm]cueva del león tú estás,
Él es el Le[E]ón de la [D]Tribu de Ju[E]dá.
[F]Solo Él es Se[A]ñor
FINAL: [F] [G] [A] [F] [G] [A]""",
    },
    {
        "titulo": "A Dios Sea la Gloria",
        "categoria": "especial",
        "tonalidad": "G",
        "letra_acordes": """1. [G]Cómo po[Em]dré agrade[C]cer [Am]tanto a[D]mor, que me has [Am]dado a [D]mí
[G]Cosas tan ma[Em]ravillo[C]sas, que no [G]logro [Em]yo comprender
Las [Am]voces de mi[C]llones de [D]Ángeles, no po[Em]drían expre[C]sar mi grati[Am]tud [D]
Todo lo que [G]soy y lo que espero ser, se lo debo todo a Él.

CORO:
A [G]Dios sea la [Bm]gloria, [Em] [Am]a Dios sea la [C]glo[D]ria, [G]
A [Bm]Dios sea la [Em]gloria por lo [C]que ha hecho en [D]mí
Con su [Bm]sangre me ha la[Em]vado, su po[Am]der me ha transfor[C]ma[D]do [Bm]
A [C]Dios sea la [D]gloria [G]por lo que ha hecho en [Em]mí

2. Quisiera consagrar mi vida a Él, y ser agradecido con mi Señor
y si algo de gloria recibo en mí, que toda sea, toda la gloria a Dios
Por[G]que suyo es el [Em]rei[E]no, el po[Am]der y la [G]glo[Em]ria
Por [G]siempre, por [Em]siempre, [G]amén, a[Em]mén [G] [D] [G]""",
    },
    {
        "titulo": "Tú Eres la Razón de Mi Vida",
        "categoria": "especial",
        "tonalidad": "G",
        "letra_acordes": """INTRO: [G] [D] [C] [Cm] [G] [Am] [D]

1. // [G]Tú, [C]eres la ra[D]zón de mi [G]vida [G7]
[C]Tú [D]eres la ra[G]zón de mi exis[G7]tir
[C]Sin tu a[D]mor enfrentar la [Em]vida no po[C]dría
[G]Sólo [Am]Tú me das va[D]lor para lu[G]char // [D]

CORO:
Yo no [G]puedo vivir sin Ti Se[D]ñor
Sin tu a[Em]mor no puedo cami[Bm]nar
Tú eres la [D]fuerza que me [C]das para lu[G]char [D]
// Cuando he ca[G]ído Tú me le[D]vantas
Si en sole[Em]dad me encuentro eres mi a[Bm]migo fiel
Cada ma[C]ñana puedo [D]ver tu luz en [G]mí //

INTERLUDIO: [D] [Em] [Bm] [C] [G] [Am] [D]

2. // Tú eres la luz en las tinieblas
De tu verdad sólo mis labios hablarán
Protégeme bajo tus alas, Padre Santo
Líbrame del engaño y la maldad //

FINAL: [C] [Cm] [G]""",
    },
    {
        "titulo": "Un Hombre Leproso",
        "categoria": "especial",
        "tonalidad": "G",
        "letra_acordes": """INTRO: [G] [Em] [C] [Am] [D]

1. Un [G]hombre leproso se acerca a Je[Am]sús medi[D]tando
Es [C]tanta la pena que él lleva por su enferme[D]dad
He o[G]ído que sanas a [Em]muchos sin [D]nada co[Bm]brarles
He o[C]ído que haces el [D]bien donde quiera que [G]vas
Por [Bm]eso te ruego que es[Em]cuches mi hu[D]milde plegaria
Si [C]quieres Se[D]ñor límpia[G]me

CORO:
[G]Quiero, [G7]quiero, [C]quiero curar tus heridas
[D]Quiero curar tus he[G]ridas, cal[Am]mar tu do[D]lor [G7]
[G]Quiero, quiero, [C]quiero que tú tengas vida
[D]Quiero limpiar el pecado de la humani[G]dad

2. De pronto un poder muy extraño recorre su cuerpo
No sabe otra cosa que hacer mas se pone a llorar
Sus manos que ayer eran sucias ahora son blancas
Limpiadas han sido por ese poder celestial
Por eso mi hermano si ahora te encuentras enfermo
Ten fe que mi Cristo está aquí y Él te quiere sanar""",
    },
    {
        "titulo": "Yo Venceré",
        "categoria": "especial",
        "tonalidad": "G",
        "letra_acordes": """INTRO: [G] [D] [C] [Am] [G] [D]

1. Sé que es di[G]fícil esta ba[D]talla,
ya no a[C]guanto esta angustia y yo [G]siento desma[Am]yar. [D]
Yo me siento per[G]dida en esta tor[D]menta,
pero en [C]medio de ella escucho una [G]voz que me [Am]dice no te rindas.

CORO:
Yo vence[D]ré, [G]camina[D]ré, pelearé esta batalla,
porque [C]Tú me sostienes
Tú me [G]das la [Am]fuerza para seguir peleando.
Por en[D]cima de la [G]prueba, yo venceré
por en[D]cima de la tormenta, yo venceré
por en[C]cima de mi soledad, yo venceré
aunque el [G]diablo no [D]quiera yo venceré
aunque el [G]diablo no quiera yo venceré
aunque el [D]diablo no quiera yo venceré
[C]YO VENCERÉ, YO VENCE[G]RÉ, YO VENCE[D]RÉ""",
    },
]


class Command(BaseCommand):
    help = "Carga alabanzas con acordes ChordPro sin duplicar"

    def handle(self, *args, **kwargs):
        creadas = 0
        actualizadas = 0

        for item in ALABANZAS:
            _, created = Alabanza.objects.update_or_create(
                titulo=item["titulo"],
                defaults={
                    "categoria": item["categoria"],
                    "tonalidad": item["tonalidad"],
                    "letra_acordes": item["letra_acordes"],
                },
            )
            if created:
                creadas += 1
            else:
                actualizadas += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"¡Listo! {creadas} alabanzas creadas, {actualizadas} actualizadas."
            )
        )