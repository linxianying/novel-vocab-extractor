"""
Curated English vocabulary tiers and irregular lemmatization maps for
filtering everyday words when extracting high-frequency difficult words
from English novels.

Tier 1 (A1-A2): ~1,100 core function words & elementary everyday lemmas.
Tier 2 (B1):    ~1,500 common intermediate everyday lemmas.
Words outside Tier 1+2 (or with advanced literary/academic morphology)
are scored as B2 / C1 / C2 study candidates.
"""

TIER1_RAW = """
a able about above across act add afraid after again against age ago agree air all
allow almost alone along already also although always am among an and angry animal
another answer any anybody anyone anything anywhere appear apple area arm around
arrive art as ask at aunt autumn away baby back bad bag ball bank bar base be bear
beat beautiful because become bed bedroom before begin behind believe bell belong
below beside best better between big bird birth bit black blood blow blue board boat
body bone book born both bottle bottom box boy bread break breakfast bridge bright
bring brother brown build burn bus business busy but buy by cake call can cap car
card care careful carry case cat catch cause center centre century certain chair
chance change cheap check cheese chicken child children choice choose church circle
city class clean clear climb clock close clothes cloud club coat coffee cold color
colour come common company compare complete computer condition continue control cook
cool copy corner correct cost could count country course cover cow cross cry cup
cut dad dance danger dangerous dark date daughter day dead deal dear death decide
deep degree describe desk die different difficult dinner direction dirty discover
dish do doctor dog dollar door double down draw dream dress drink drive drop dry
duck during each ear early earth east easy eat egg eight either else empty end enemy
energy engine enjoy enough enter equal especially even evening ever every everybody
everyone everything everywhere exact example except excite excuse exercise expect
expensive explain eye face fact fail fair fall family famous far farm fast fat
father fear feed feel feeling few field fight fill film final find fine finger finish
fire first fish five fix flat floor flower fly follow food foot football for force
foreign forest forget form forward four free fresh Friday friend friendly from front
fruit full fun funny future game garden gas gate general get girl give glad glass go
god gold good goodbye govern government grandfather grandmother grass gray great
green grey ground group grow guess guest guide gun hair half hall hand happen happy
hard hat hate have he head health hear heart heat heavy hello help her here hers
herself hi hide high hill him himself his history hit hold hole holiday home hope
horse hospital hot hotel hour house how however huge human hundred hungry hurry hurt
husband I ice idea if ill imagine important impossible in include increase indeed
inside instead interest interesting into introduce invite iron is island it its
itself jacket January job join joke journey joy judge July jump June just keep key
kick kid kill kind king kitchen knee knife knock know knowledge lady lake land
language large last late laugh law lay lazy lead leaf learn least leave left leg
lend less lesson let letter level lie life lift light like likely line lion lip list
listen little live local lock long look lose lot loud love low luck lucky lunch
machine mad magic mail main make man manage many map March mark market marry master
match matter May maybe me meal mean meaning meat medicine meet meeting member memory
mention message metal meter metre middle might mile milk million mind mine minute
mirror miss mistake mix modern moment Monday money monkey month moon more morning
most mother mountain mouse mouth move movie much mud music must my myself name
narrow nation national nature near nearly necessary neck need neighbor neighbour
neither nervous net never new news newspaper next nice night nine no nobody noise
noisy none noon nor north nose not note nothing notice November now nowhere number
nurse nut object ocean October of off offer office officer often oil ok okay old on
once one only open opinion opposite or orange order ordinary other our ours ourselves
out outside over own page pain paint pair palace pale pan paper parent park part
particular party pass past path patient pay peace pen pencil people pepper per
perhaps period person personal pet phone photo piano pick picture pie piece pig pink
place plan plane plant plastic plate play player pleasant please pleasure plenty
pocket poem point police polite pool poor popular position possible post pot potato
pound pour power practice practise prepare present president press pretty prevent
price pride primary prince princess print prison private prize probably problem
produce product program programme promise proper protect proud prove provide public
pull punish pupil pure purple purpose push put quarter queen question quick quiet
quite rabbit race radio rain raise rat rather reach read ready real realize realise
really reason receive recent recognize recognise record red reduce refer refuse
regard regular relation remember remove rent repair repeat reply report represent
require research rest restaurant result return rice rich ride right ring rise river
road rock role roll roof room root rope rose rough round route row royal rub rubber
rule run rush sad safe safety sail salad sale salt same sand sandwich satisfy
Saturday save say scale scene school science scientist scissors score sea search
season seat second secret section see seed seem seldom select self sell send sense
sentence separate September serious servant serve service set settle seven several
sew sex shade shadow shake shall shame shape share sharp she sheep sheet shelf shell
shine ship shirt shoe shoot shop shore short should shoulder shout show shower shut
sick side sight sign signal silence silent silk silly silver similar simple since
sing single sink sir sister sit site situation six size skill skin skirt sky sleep
slide slight slip slow small smell smile smoke smooth snake snow so soap social
society sock soft soil soldier solid some somebody someone something sometimes
somewhere son song soon sorry sort sound soup sour south space speak special speech
speed spell spend spill spin spirit spite split spoon sport spot spread spring square
stage stair stamp stand standard star start state station stay steal steam steel
step stick stiff still stomach stone stop store storm story stove straight strange
stranger stream street strength stretch strict strike string strong structure
struggle student study stuff stupid style subject succeed success such sudden suffer
sugar suggest suit suitable summer sun Sunday supper supply support suppose sure
surface surprise surround sweet swim swing sword symbol system table tail take tale
talk tall tank tap tape target task taste tax tea teach teacher team tear tell ten
tend tennis tent term terrible test text than thank that the theater theatre their
theirs them themselves then there therefore these they thick thief thin thing think
third thirst thirsty thirteen thirty this thorough though thought thousand thread
threat three throat through throw thumb Thursday thus ticket tidy tie tiger tight
till time tin tiny tip tire tired title to today toe together toilet tomorrow ton
tongue tonight too tool tooth top topic total touch tough tour toward towards towel
tower town toy track trade tradition traffic train translate transport trap travel
tray treat tree tremble trend trial tribe trick trip trouble trousers truck true
trust truth try Tuesday tune turn twelve twenty twice twin two type typical ugly
umbrella uncle under understand uniform union unit unite universe university unless
until up upon upper upset upstairs urban urge us use useful usual valley value
variety various vegetable vehicle very victory video view village violence violent
violin visit visitor voice volume vote wage wait wake walk wall want war warm warn
wash waste watch water wave way we weak wealth wear weather wedding Wednesday week
weekend weigh weight welcome well west wet what whatever wheel when whenever where
wherever whether which while whip whisper whistle white who whole whom whose why
wide wife wild will win wind window wine wing winter wire wise wish with within
without wolf woman wonder wonderful wood wooden wool word work worker world worry
worse worst worth would wound wrap write writer wrong yard year yellow yes yesterday
yet you young your yours yourself youth zero zoo
"""

TIER2_RAW = """
abandon ability abroad absence absent absolute absorb abstract abuse academic accept
access accident accompany accomplish account accurate accuse achieve acid acknowledge
acquire adapt addition additional address adequate adjust administration admire admit
adopt adult advance advantage adventure advertise advice advise affair affect afford
agency agent aggressive agriculture ahead aid aim aircraft airline alarm album
alcohol alert alien alike alive allege alliance allocate ally alter alternative
altogether amateur amaze ambition ambulance amend amount amuse analysis analyze
analyse ancestor ancient angle ankle anniversary announce annoy annual anticipate
anxiety anxious apart apartment apologize apologise apparent appeal appetite applaud
apply appoint appreciate approach appropriate approval approve approximately
architect architecture archive argue argument arise armed army arrange arrangement
arrest arrival arrow article artificial artist aside asleep aspect assault assert
assess asset assign assist assistance assistant associate association assume assure
astonish athlete atmosphere attach attack attain attempt attend attention attitude
attorney attract attraction attractive attribute auction audience author authority
auto automatic available avenue average avoid await awake award aware awareness
awesome awful awkward axis bachelor background bacon bacteria badge badly bake
balance balcony bald ballet balloon ballot ban banana band bang banner bare barely
bargain bark barn barrel barrier baseball basement basic basin basis basket
basketball bat bath bathroom battery battle bay beach beam bean beard beast beauty
behalf behave behavior behaviour belly belt bench bend beneath benefit berry beside
bet betray beyond bias bible bicycle bid bike bill billion bind biology birch
birthday biscuit bishop bite bitter blade blame blank blanket blast blaze bleed
blend bless blind blink block blond blonde bloom blossom blouse clue boast bob boil
bold bolt bomb bond bonus booking boom boost boot border bore boring borrow boss
bother bounce bound boundary bow bowl box bracket brain brake branch brand brass
brave breach breakdown breath breathe breed breeze brew brick bride brief briefly
brighten brilliant brim broadcast broccoli bronze brook broom brow bruise brush
bubble buck bucket bud budget buffalo bug bulb bulk bull bullet bunch bundle burden
bureau burial burst bury bush butcher butter butterfly button buyer buzz cab
cabin cabinet cable cafe cage calculate calendar calf calm camel camera camp
campaign campus canal cancel cancer candidate candle candy cane cannon canoe canvas
cap capable capacity cape capital captain capture carbon career careful careless
cargo carpet carriage carrier carrot cart cartoon carve cascade cash casino cast
castle casual catalog catalogue catch category cater cathedral cattle caution
cautious cave cease ceiling celebrate celebration celebrity cell cellar cement
cemetery census ceramic cereal ceremony certain certainty certificate chain
chairman chalk challenge chamber champion championship channel chaos chap chapel
chapter character characteristic characterize characterise charge charity charm
chart charter chase chat cheap cheat check cheek cheer cheerful chef chemical
chemistry cheque cherry chest chew chick chief childhood chilly chimney chin china
chip chocolate choir choke cholesterol chop chord chorus chosen chronic chunk cigar
cigarette cinema circuit circular circulate circumstance circus cite citizen
citizenship citrus civil civilian civilization civilize claim clamp clan clap clarify
clash clasp classic classical classify classroom clause claw clay clerk clever click
client cliff climate climax cling clinic clip cloak clog clone closet cloth clothe
clothing clown clue clumsy cluster clutch coach coal coalition coarse coast coastal
cock cocktail cocoa code coffee coffin coil coin coincide cold collar colleague
collect collection collective collector college collision colonel colony colorful
colourful column comb combat combination combine comedy comfort comfortable comic
command commander comment commerce commercial commission commit commitment committee
commodity commonly communicate communication communist community compact companion
comparable comparative comparison compartment compass compel compensate compete
competition competitive competitor complain complaint complement complex complexity
complicate complicated component compose composition compound comprehensive compress
comprise compromise compute conceal concede conceive concentrate concentration
concept concern concert conclude conclusion concrete condemn condition conduct
conference confess confidence confident confine confirm conflict confront confuse
confusion congratulate congress connect connection conquer conscience conscious
consciousness consensus consent consequence conservation conservative consider
considerable consideration consist consistent console constant constitute
constitution construct construction consult consultant consume consumer consumption
contact contain container contemporary contend content contest context continent
continual continue continuous contract contrast contribute contribution controversial
controversy convenience convenient convention conventional conversation convert
convey convict conviction convince cook cookie cool cooperate cooperation coordinate
cop cope copper copyright coral cord core cork corn corporate corporation correct
correspond corridor corrupt corruption cosmetic cosmic cost costume cottage cotton
couch cough council counsel count counter counterpart countless county couple
courage course court courtesy cousin coverage coward cozy crack cradle craft cram
crane crash crate crawl crazy cream create creation creative creator creature
credit creek creep crew cricket crime criminal cripple crisis crisp criterion
critic critical criticism criticize crop crossing crow crowd crown crucial crude
cruel cruise crumb crumble crunch crush crust crystal cube cucumber cue cuff
cultivate culture cup cupboard cure curiosity curious curl currency current curry
curse curtain curve cushion custom customer customs cute cycle cylinder dad daily
dairy dam damage damp danger dare daring dark darkness darling dart dash data
database date dawn daylight dazzle dead deadly deaf deal dealer dean debate debris
debt decade decay deceive December decent decide decision deck declare decline
decorate decrease dedicate deed deem deeply deer defeat defend defendant defense
defence defensive deficit define definite definitely definition defy degree delay
delegate delete deliberate delicate delicious delight deliver delivery demand
democracy democrat democratic demonstrate denial dense density dental dentist deny
depart department departure depend dependent depict deploy deposit depress depression
depth deputy derive descend describe description desert deserve design designer
desire desktop despair desperate despite dessert destination destiny destroy
destruction detail detect detective detector determination determine devastate
develop development device devil devise devote diagram dial dialog dialogue diamond
diary dice dictate dictionary diet differ difference different differently difficult
difficulty dig digest digital dignity dilemma dilute dim dimension diminish dine
dining dinner dip diplomat direct direction directly director directory dirt
disable disadvantage disagree disappear disappoint disaster disc discard discipline
disclose discount discourage discourse discovery discreet discriminate discuss
discussion disease disguise disgust dish dishonest disk dismiss disorder display
disposal dispose dispute disrupt dissolve distance distant distinct distinction
distinguish distort distract distress distribute distribution district disturb ditch
dive diverse diversity divide divine division divorce dizzy dock doctor doctrine
document documentary dodge doll domain domestic dominant dominate donate donation
donkey donor doom doorstep dosage dose dot double doubt dough dove downward
doze dozen draft drag dragon drain drama dramatic drastically drawer dread
dreamer dreary drift drill drinker drip drive driver drop drought drown drug drum
drunk dual duck due duke dull dumb dump dune duplicate durable duration dusk dust
duty dwarf dwell dye dynamic eager eagle earl early earn earnest earnings earring
earthquake ease easily eastern easy echo economic economics economist economy
edition editor editorial educate education educator effect effective effectively
efficiency efficient effort egg ego eight eighteen eighty either elaborate elbow
elder elderly elect election electric electrical electricity electronic elegant
element elementary elephant elevate elevator eleven eligible eliminate elite
elsewhere email embark embarrass embassy embed embrace emerge emergency emission
emotion emotional emperor emphasis emphasize empire employ employee employer
employment empower enable enact enclose encounter encourage end endless endorse
endure enemy energetic enforce engage engine engineer enhance enormous ensure
enterprise entertain entertainment enthusiasm enthusiastic entire entirely entitle
entity entrance entry envelope environment environmental envy episode equal equally
equation equip equipment equivalent era erase erect erode error escape escort
essay essence essential establish establishment estate estimate eternal ethic ethical
ethnic evaluate evaporate eve even evening event eventually eventual ever evidence
evident evil evolution evolve exact exactly exaggerate exam examine example exceed
excel excellent exception excess excessive exchange excite excitement exclude
exclusive excuse execute executive exempt exercise exhaust exhibit exhibition exile
exist existence exit exotic expand expansion expect expectation expedition expel
expense expensive experience experiment expert expertise expire explain explanation
explicit explode exploit explore explosion explosive export expose exposure express
expression extend extension extensive extent exterior external extinct extra extract
extraordinary extreme extremely eye eyebrow eyelash eyelid fabric fabulous face
facility fact faction factor factory faculty fade fail failure faint fair fairly
fairy faith faithful fake fall false fame familiar family famine famous fan fancy
fantastic fantasy fare farewell farm farmer fascinate fashion fashionable fast
fasten fatal fate father fatigue fault favor favour favorable favourite fax fear
fearful feast feat feather feature February federal fee feed feedback feel fellow
female feminine fence ferry fertile festival fetch fever fiber fibre fiction
fierce fifteen fifth fifty fig fight fighter figure file fill filter filth final
finally finance financial find finding fine finger finish finite fireman fireplace
firm firmly first fiscal fish fisherman fist fit fitness five fix fixture flag
flame flank flap flare flash flask flat flatter flavor flavour flaw flea flee
fleet flesh flex flexible flick flight fling flip float flock flood floor flour
flourish flow flower flu fluctuate fluent fluid flush flute flutter fly foam focus
fog fold folk follow follower fond font food fool foolish foot footage football
footstep forbid force forecast forehead foreign foreigner forest forever forge
forget forgive fork form formal format formation former formula forth fortunate
fortunately fortune forty forum forward fossil foster foul found foundation founder
fountain four fourteen fourth fox fraction fragile fragment frame framework frank
fraud free freedom freely freeze freight frequent frequently fresh friction Friday
fridge friend friendship fright frighten frog front frontier frost frown frozen
fruit fry fuel fulfill full fully fun function fund fundamental funeral funny fur
furious furnace furnish furniture further furthermore fury fuse fusion fuss future
gain galaxy gallery gallon gallop gamble gang gap garage garbage garden garlic
garment gas gasoline gasp gate gather gauge gay gaze gear gem gender gene general
generally generate generation generous genetic genius gentle gentleman genuine
geography geology geometry germ gesture get ghost giant gift gifted giggle ginger
giraffe girl give glacier glad glance glare glass gleam glide glimpse glitter
global globe gloom gloomy glorious glory glove glow glue goal goat god goddess
gold golden golf good goodbye goods goose gorgeous gospel gossip govern governor
gown grab grace graceful grade gradual gradually graduate grain gram grammar grand
grandchild granddaughter grandfather grandmother grandparent grandson grant grape
graph grasp grass grateful grave gravel gravity gravy gray graze grease great
greatly greed greedy green greenhouse greet greeting grey grief grieve grill grim
grin grind grip groan grocery groom groove gross ground group grove grow growth
grumble grunt guarantee guard guardian guess guest guidance guide guideline guilt
guilty guitar gulf gum gun guru gut guy gym habit habitat hail hair haircut half
hall hallway halt ham hamburger hammer hand handful handicap handle handsome hang
happen happily happiness happy harbor harbour hard harden hardly hardship hardware
harm harmful harmless harmony harness harp harsh harvest haste hasten hasty hat
hatch hate hatred haul haunt have haven hawk hay hazard head headache headline
headquarters heal health healthy heap hear hearing heart heat heater heave heaven
heavy hedge heel height heir helicopter hell hello helmet help helpful helpless
hence hen herb herd here heritage hero heroic heroin hers hesitate hesitation hey
hide high highlight highly highway hike hill hint hip hire historian historic
historical history hit hive hobby hockey hold holder hole holiday hollow holy home
homeland homeless homemade homework honest honesty honey honor honour hook hop
hope hopeful hopeless horizon horizontal horn horrible horror horse hose hospital
host hostage hostile hot hotel hound hour house household hover how however howl
hug huge huh human humanity humble humor humour hundred hunger hungry hunt hunter
hurdle hurl hurricane hurry hurt husband hush hut hybrid hygiene hymn hypothesis
ice iceberg icon icy ideal identical identify identity ideology idiom idiot idle
idol ignore ill illegal illness illusion illustrate image imaginary imagination
imagine imitate immediate immediately immense immigrant immigration immune impact
impair impart impatient implement implication imply import importance important
impose impossible impress impression impressive imprison improve improvement impulse
inadequate incentive inch incident incline include including income incorporate
increase increasingly incredible indeed independence independent index indicate
indication indicator indifferent indirect individual indoor induce indulge industrial
industry inevitable infant infect infection infer inferior infinite inflation
influence inform informal information infrastructure ingredient inhabit inhabitant
inherent inherit initial initially initiate initiative inject injure injury ink
inland inn inner innocent innovation input inquire inquiry insect insert inside
insight insist inspect inspection inspector inspiration inspire install installation
instance instant instantly instead instinct institute institution instruct
instruction instructor instrument insult insurance insure intact integrate integrity
intellect intellectual intelligence intelligent intend intense intensity intensive
intent intention interact interaction interest interesting interfere interior
intermediate internal international internet interpret interpretation interrupt
interval intervene interview intimate into introduce introduction invade invasion
invent invention invest investigate investigation investment investor invisible
invitation invite involve involvement inward iron irony island isolate issue item
ivory jacket jail jam January jar jaw jazz jealous jeans jelly jerk jet jewel
jewelry job jog join joint joke jolly journal journalism journalist journey joy
joyful judge judgment judicial jug juice juicy July jump junction June jungle
junior junk jury just justice justify keen keep keeper kernel kettle key keyboard
kick kid kidnap kidney kill killer kilogram kilometer kilometre kin kind kindness
king kingdom kiss kit kitchen kite kitten knee kneel knife knight knit knob knock
knot know knowledge lab label labor labour lace lack lad ladder lady lag lake lamb
lame lamp land landing landlord landmark landscape lane language lantern lap laptop
large largely laser last late lately later latest latter laugh laughter launch
laundry lava law lawn lawsuit lawyer lay layer layout lazy lead leader leadership
leaf league leak lean leap learn learning lease least leather leave lecture left
leg legacy legal legend legislation legitimate leisure lemon lend length lens
leopard less lessen lesson let letter level lever levy liability liable liar
liberal liberty library license licence lick lid lie lieutenant life lifetime lift
light lighten lightning like likely likewise limb lime limit limitation limited
limp line linear linen liner linger link lion lip liquid liquor list listen
literacy literal literally literary literature liter litre litter little live lively
liver livestock living load loaf loan lobby local locate location lock lodge loft
log logic logical lonely long look loop loose loosen loot lord lorry lose loss
lot lotion loud lounge lousy love lovely lover low lower loyal loyalty luck lucky
luggage lumber lump lunar lunch lung lure lush luxury lyric machine machinery mad
magazine magic magical magnet magnificent maid mail main mainly mainland maintain
maintenance major majority make makeup male mall mammal man manage management
manager mandate maneuver mango manner mansion manual manufacture manuscript many
map maple marathon marble march margin marine mark market marketing marriage
married marry marsh marshal martial mask mass massacre massive master mat match
mate material math mathematics matter mature maximum may maybe mayor maze me
meadow meal mean meaning meanwhile measure measurement meat mechanic mechanical
mechanism medal media medical medication medicine medieval medium meet meeting
melody melon melt member membership memorial memory mend mental mentality mention
menu merchant mercy mere merely merge merit merry mesh mess message messenger
metal meter method metric metropolitan mice micro microphone microscope microwave
midday middle midnight midst might mighty migrate mild mile military milk mill
millimeter million mimic mind mine mineral mingle miniature minimal minimize
minimum minister ministry minor minority mint minus minute miracle mirror misery
miss missile missing mission mist mistake mix mixture moan mob mobile mock mode
model moderate modern modest modify module moist moisture mold molecule mom
moment momentum Monday monetary money monitor monkey monster month monthly monument
mood moon moral morale more moreover morning mortal mortar mosaic mosque mosquito
moss most mostly motel mother motion motivate motive motor motorcycle motto mount
mountain mouse mouth move movement movie mow much mud muddy mug multiple multiply
municipal murder murmur muscle museum mushroom music musical musician must mustard
mute mutter mutual my mystery mystic myth nail naive naked name nap napkin
narrative narrow nasty nation national native natural naturally nature naval
navigate navy near nearby nearly neat necessarily necessary neck necklace need
needle negative neglect negotiate negotiation neighbor neighbourhood neither nephew
nerve nervous nest net network neutral never nevertheless new newly news newsletter
newspaper next nice nick nickname niece night nightmare nine nineteen ninety ninth
nitrogen noble nobody nod noise noisy nominate none nonetheless nonsense noodle
noon nor norm normal normally north northern nose not notable note notebook nothing
notice notify notion notorious noun nourish novel novelty November now nowadays
nowhere nuclear nude nuisance numb number numerous nurse nursery nut nutrition
nylon oak oar oasis oat oath obey object objection objective obligation oblige
obscure observe observer obsession obstacle obtain obvious obviously occasion
occasional occupy occur ocean October odd odds odor odour offend offense offence
offensive offer office officer official offset often oil okay old olive Olympic
omit once one onion online only onto onward ooze open opening opera operate
operation operator opinion opponent opportunity oppose opposite opposition opt
optical optimism optimistic option oral orange orbit orchard orchestra order
ordinary ore organ organic organism organization organize orient origin original
originally ornament orphan orthodox other otherwise ought ounce our outcome
outdoor outer outfit outing outlet outline outlook output outrage outside
outstanding oval oven over overall overcome overflow overhead overlap overlook
overnight overseas oversee overtake overthrow overwhelm owe owl own owner ownership
ox oxygen oyster pace pack package packet pad paddle page pain painful paint
painter painting pair palace pale palm pan pancake panda panel panic pants papa
paper parade paradise paragraph parallel paralyze parcel pardon parent parish park
parking parliament part partial partially participant participate particle
particular particularly partly partner partnership party pass passage passenger
passion passionate passive passport past pasta paste pastime pastry pat patch
patent path patience patient patrol patron pattern pause pave paw pay payment pea
peace peaceful peach peak peanut pear pearl peasant pebble peculiar pedal peel
peer peg pen penalty pencil pending penetrate penguin penny pension people pepper
per perceive percent percentage perception perch perfect perfectly perform
performance performer perfume perhaps peril period periodic permanent permission
permit persist person personal personality personally personnel perspective
persuade persuasion pest pet petal petition petrol petty phase phenomenon philosophy
phone photo photograph photographer photography phrase physical physician physics
piano pick pickle picnic picture pie piece pier pierce pig pigeon pile pill pillar
pillow pilot pin pinch pine pineapple pink pint pioneer pipe pirate pit pitch
pity pizza place plague plain plan plane planet plank plant plantation plaster
plastic plate platform plausible play player playground plea plead pleasant please
pleasure pledge plenty plot plow plug plum plumber plump plunge plural plus plush
pocket pod poem poet poetic poetry point poison poke polar pole police policeman
policy polish polite political politician politics poll pollute pollution polo pond
ponder pony pool poor pop pope popular popularity population porch pork port
portable porter portion portrait pose position positive possess possession possible
possibly post postage poster postpone pot potato potential pottery pouch poultry
pound pour poverty powder power powerful practical practice practise praise pray
prayer preach precede precious precise precision predict prefer preference pregnant
prejudice preliminary premier premise premium prepare prescribe presence present
presentation preserve preside president press pressure presumably presume pretend
pretty prevail prevent previous previously prey price pride priest primary prime
primitive prince princess principal principle print printer prior priority prison
prisoner privacy private privilege prize pro probable probably probe problem
procedure proceed process procession proclaim produce product production productive
profession professional professor profile profit profound program programme progress
prohibit project prominent promise promote prompt prone pronounce proof propaganda
proper properly property prophecy prophet proportion proposal propose prose
prosecute prospect prosper prosperity protect protection protein protest proud prove
provide province provision provoke proximity prudent pub public publication
publicity publish publisher pudding puddle puff pull pulse pump pumpkin punch
punctual punish punishment pupil puppet puppy purchase pure purple purpose purse
pursue pursuit push put puzzle pyramid qualify quality quantity quarrel quarter
quartz queen queer quench query quest question queue quick quickly quiet quietly
quilt quit quite quiz quota quote rabbit race racial rack radar radiation radical
radio radish radius raft rag rage raid rail railroad railway rain rainbow raise
rake rally ram ranch random range rank rapid rapidly rare rarely rash rat rate
rather ratio rational rattle raw ray razor reach react reaction read reader readily
reading ready real realistic reality realize really realm reap rear reason
reasonable rebel rebellion rebuild recall receipt receive recent recently reception
recipe recipient reciprocal recite reckon recognize recommend recommendation record
recover recovery recreation recruit rectangle recur recycle red redeem reduce
reduction reed reef reel refer reference refine reflect reflection reform refresh
refrigerator refuge refugee refund refuse regard regardless regime region regional
register regret regular regularly regulate regulation rehearsal rehearse reign
reinforce reject relate relation relationship relative relatively relax release
relevant reliable relief relieve religion religious reluctant rely remain remainder
remains remark remarkable remedy remember remind remote removal remove render renew
rent repair repeat repeated replace reply report reporter represent representative
reproduce republic reputation request require requirement rescue research researcher
resemble resent reservation reserve reservoir reside resident resign resist
resistance resolve resort resource respect respective respond response responsibility
responsible rest restaurant restore restrain restrict restriction result resume
retail retain retire retirement retreat return reveal revenge revenue reverse review
revise revision revive revolt revolution revolutionary reward rhythm rib ribbon rice
rich rid riddle ride rider ridge ridiculous rifle right rigid rim ring rinse riot
rip ripe ripple rise risk risky ritual rival river road roar roast rob robbery
robe robot robust rock rocket rod role roll romance romantic roof room root rope
rose rot rotten rough roughly round route routine row royal rub rubber rubbish ruby
rude rug rugby ruin rule ruler rumor rumour run runner rural rush rust rusty ruth
sack sacred sacrifice sad saddle sadly sadness safe safely safety sail sailor saint
sake salad salary sale salmon salon salt salty salute same sample sanction sand
sandal sandwich sane sanity Santa satellite satin satisfaction satisfy Saturday
sauce saucer sausage savage save saving saw say saying scale scan scandal scar
scarce scarcely scare scarf scatter scenario scene scenery scent schedule scheme
scholar scholarship school science scientific scientist scissors scold scoop scope
score scorn scout scramble scrap scrape scratch scream screen screw script scrub
sculpture sea seal seam search season seat second secondary secret secretary
section sector secular secure security see seed seek seem segment seize seldom
select selection self selfish sell seller semester senate senator send senior
sensation sense sensible sensitive sentence sentiment separate separation September
sequence series serious seriously sermon serpent servant serve server service
session set setting settle settlement seven seventeen seventy several severe
severely sew sex sexual shabby shade shadow shaft shake shall shallow shame shape
share shark sharp sharpen shatter shave shaw she shed sheep sheer sheet shelf
shell shelter shepherd sheriff shield shift shine shiny ship shirt shiver shock
shoe shoot shop shopping shore short shortage shortly shorts shot should shoulder
shout shove shovel show shower shred shriek shrill shrimp shrine shrink shrug
shut shuttle shy sibling sick side sidewalk sideways siege sigh sight sign signal
signature significance significant silence silent silk silly silver similar
similarly simple simplicity simplify simply simulate simultaneous sin since sincere
sing singer single sink sip sir siren sister sit site situate situation six sixteen
sixty size skate skeleton sketch ski skill skilled skillful skim skin skip skirt
skull sky slab slack slam slap slash slate slaughter slave slavery sled sleep
sleeve slender slice slick slide slight slightly slim slime sling slip slipper
slippery slit slogan slope slot slow slowly slum slumber slump sly smack small
smart smash smell smile smoke smooth snack snail snake snap snare snatch sneak
sneer sneeze sniff snore snout snow soak soap soar sob soccer social socialism
society sock socket soda sodium sofa soft soften software soil solar soldier sole
solemn solid solidarity solitary solo solution solve some somebody somehow someone
something sometime sometimes somewhat somewhere son song soon soothe sophisticated
sore sorrow sorry sort soul sound soup sour source south southern souvenir sow
spacecraft space spade span spare spark sparkle sparrow spatial spawn speak
speaker spear special specialist specialty species specific specifically specify
specimen spectacle spectacular spectrum speculate speech speed spell spend sphere
spice spicy spider spill spin spine spiral spirit spiritual spit spite splash
splendid split spoil spoke spokesman sponge sponsor spontaneous spoon sport spot
spouse spray spread spring sprinkle sprint sprout spur spy squad square squash
squat squeak squeeze squid stab stability stable stack stadium staff stage
stagger stain stair stake stale stalk stall stamp stand standard standing
standpoint staple star stare stark start startle starve state statement static
station stationary statistics statue status stay steady steak steal steam steel
steep steer stem step stereo stern stew stick sticky stiff still stimulate sting
stink stir stitch stock stocking stomach stone stool stoop stop storage store
storm story stout stove straight straightforward strain strand strange stranger
strap strategy straw strawberry stray streak stream street strength strengthen
stress stretch strict strictly stride strike striking string strip stripe strive
stroke stroll strong strongly structure struggle stubborn stuck student studio study
stuff stumble stump stun stunt stupid sturdy style subject subjective submarine
submit subsequent subsidy substance substantial substitute subtle suburb subway
succeed success successful successfully succession successor such suck sudden
suddenly sue suffer sufficient sugar suggest suggestion suicide suit suitable suite
sum summarize summary summer summit summon sun Sunday sunflower sunlight sunny
sunrise sunset sunshine super superb superficial superior supermarket supervise
supper supplement supply support suppose supreme sure surely surf surface surge
surgeon surgery surname surplus surprise surrender surround survey survival survive
survivor suspect suspend suspicion suspicious sustain swallow swamp swan swap swarm
sway swear sweat sweater sweep sweet swell swift swim swing switch sword symbol
sympathetic sympathy symphony symptom syndrome synonym syntax synthesis synthetic
syrup system systematic table tablet tackle tact tag tail tailor take tale talent
talk tall tame tan tangle tank tap tape target tariff task taste tasty tattoo
tavern tax taxi tea teach teacher team tear tease technical technique technology
tedious teen teenager teeth telegraph telephone telescope television tell temper
temperature temple temporary tempt temptation ten tenant tend tendency tender
tennis tense tension tent tenth term terminal terminate terrace terrain terrible
terrific terrify territory terror terrorism terrorist test testify testimony text
textbook textile texture than thank thankful thanks that thaw the theater theatrical
theft their them theme themselves then theology theory therapy there thereby
therefore thermal thermometer these thesis they thick thief thigh thin thing
think third thirst thirsty thirteen thirty this thorn thorough thoroughly those
though thought thoughtful thousand thread threat threaten three threshold thrift
thrill thrive throat throne throng through throughout throw thrust thumb thunder
Thursday thus tick ticket tickle tide tidy tie tier tiger tight tighten tile till
tilt timber time timely timid tin tiny tip tiptoe tire tired tissue title to toad
toast tobacco today toe together toil toilet token tolerate toll tomato tomb
tomorrow ton tone tongue tonight too tool tooth top topic torch torment tornado
torpedo torrent tortoise toss total totally touch tough tour tourism tourist
tournament tow toward towel tower town toxic toy trace track tract tractor trade
trademark tradition traditional traffic tragedy tragic trail trailer train trainer
training trait traitor tram tramp trample trance tranquil transact transaction
transfer transform transit transition translate translation transmit transparent
transport trap trash trauma travel tray tread treasure treasury treat treatment
treaty tree trek tremble tremendous trench trend trial triangle tribe tribute trick
trickle trigger trim trio trip triple triumph trivial trolley troop trophy tropical
trot trouble trough trousers trout truck true truly trumpet trunk trust truth try
tub tube tuck Tuesday tuft tug tulip tumble tummy tumor tuna tune tunnel turban
turf turkey turmoil turn turnip turtle tutor twelve twenty twice twig twilight twin
twinkle twist two type typical typically tyrant ugly ultimate ultimately umbrella
unable unanimous uncle uncover under undergo undergraduate underground underline
underlying undermine underneath understand understanding undertake undo undoubtedly
uneasy unemployment unexpected unfair unfold unfortunate unfortunately unhappy
uniform unify union unique unit unite unity universal universe university unjust
unknown unless unlike unlikely unlimited unload unlock unlucky unnecessary unpack
unpleasant unprecedented unravel unreal unreasonable unrest unsafe unsatisfactory
unusual unwilling up update upgrade uphold upon upper upright uproar upset upside
upstairs upstream upward urban urge urgent us usage use useful useless user usual
usually utensil utility utilize utmost utter vacant vacation vaccinate vacuum vague
vain valid valley valuable value valve van vanish vanity vapor vapour variable
variation variety various vary vase vast vat vault vegetable vegetarian vegetation
vehicle veil vein velocity velvet vendor veneer vengeance venom vent venture venue
verb verbal verdict verge verify versatile verse version versus vertical very
vessel vest veteran veto via viable vibrant vibrate vice vicinity vicious victim
victory video view viewer viewpoint vigor vigour viking vile villa village villain
vine vinegar vineyard vintage violate violation violence violent violet violin
virgin virtual virtue virus visa visible vision visit visitor visual vital vitamin
vivid vocabulary vocal vocation vodka vogue voice void volcano volley volt voltage
volume voluntary volunteer vomit vote voter vouch vow vowel voyage vulgar
vulnerable wade wafer waffle wag wage wagon waist wait waiter waitress waive wake
walk wall wallet walnut wander want war ward warden wardrobe ware warehouse warfare
warm warmth warn warning warp warrant warrior wary wash wasp waste watch water
waterfall waterproof wave wax way we weak weaken weakness wealth wealthy weapon wear
weary weather weave web wedding wedge Wednesday weed week weekday weekend weekly
weep weigh weight weird welcome weld welfare well west western wet whale wharf what
whatever wheat wheel when whenever where whereas whereby wherever whether which
while whim whine whip whirl whisk whisker whisky whisper whistle white who whoever
whole wholesale wholesome wholly whom whose why wicked wide widely widen widespread
widow width wield wife wild wilderness wildlife will willing willow win wince wind
window windy wine wing wink winner winter wipe wire wisdom wise wish wit witch with
withdraw wither withhold within without witness witty wizard wobble woe wolf woman
womb wonder wonderful wood wooden wool word work worker workshop world worldwide
worm worn worry worse worship worst worth worthless worthy would wound wrap wrath
wreath wreck wrench wrestle wriggle wring wrinkle wrist write writer wrong wrote
wrought yacht yard yarn yawn year yearly yearn yeast yell yellow yelp yes yesterday
yet yield yoga yogurt yolk you young youngster your yours yourself youth zebra zero
zest zigzag zinc zip zone zoo zoom
"""

IRREGULAR_LEMMAS = {
    "abode": "abide", "arisen": "arise", "arose": "arise", "ate": "eat",
    "awoke": "awake", "awoken": "awake", "bade": "bid", "beaten": "beat",
    "became": "become", "befallen": "befall", "befell": "befall", "began": "begin",
    "begun": "begin", "beheld": "behold", "bent": "bend", "bereft": "bereave",
    "besought": "beseech", "bet": "bet", "bidden": "bid", "bit": "bite",
    "bitten": "bite", "bled": "bleed", "blew": "blow", "blown": "blow",
    "bore": "bear", "borne": "bear", "bought": "buy", "bound": "bind",
    "bred": "breed", "broke": "break", "broken": "break", "brought": "bring",
    "built": "build", "burnt": "burn", "burst": "burst", "came": "come",
    "caught": "catch", "children": "child", "chose": "choose", "chosen": "choose",
    "clad": "clothe", "cleft": "cleave", "clove": "cleave", "cloven": "cleave",
    "clung": "cling", "crept": "creep", "dealt": "deal", "did": "do",
    "done": "do", "drank": "drink", "drawn": "draw", "dreamt": "dream",
    "drew": "draw", "driven": "drive", "drove": "drive", "drunk": "drink",
    "dug": "dig", "dwelt": "dwell", "eaten": "eat", "fallen": "fall",
    "fed": "feed", "feet": "foot", "fell": "fall", "felt": "feel",
    "fled": "flee", "flew": "fly", "flung": "fling", "flown": "fly",
    "forbade": "forbid", "forbidden": "forbid", "forbore": "forbear",
    "forborne": "forbear", "foreseen": "foresee", "foresaw": "foresee",
    "foretold": "foretell", "forgave": "forgive", "forgiven": "forgive",
    "forgot": "forget", "forgotten": "forget", "forsaken": "forsake",
    "forsook": "forsake", "fought": "fight", "found": "find", "froze": "freeze",
    "frozen": "freeze", "gave": "give", "geese": "goose", "given": "give",
    "gone": "go", "got": "get", "gotten": "get", "grew": "grow",
    "ground": "grind", "grown": "grow", "had": "have", "heard": "hear",
    "held": "hold", "hid": "hide", "hidden": "hide", "hung": "hang",
    "kept": "keep", "knelt": "kneel", "knew": "know", "known": "know",
    "laden": "lade", "laid": "lay", "lain": "lie", "lay": "lie",
    "leant": "lean", "leapt": "leap", "learnt": "learn", "led": "lead",
    "left": "leave", "lent": "lend", "lit": "light", "lost": "lose",
    "made": "make", "meant": "mean", "men": "man", "met": "meet",
    "mice": "mouse", "misled": "mislead", "mistaken": "mistake",
    "mistook": "mistake", "misunderstood": "misunderstand", "mown": "mow",
    "overcame": "overcome", "overseen": "oversee", "oversaw": "oversee",
    "overtaken": "overtake", "overthrew": "overthrow", "overthrown": "overthrow",
    "overtook": "overtake", "oxen": "ox", "paid": "pay", "partaken": "partake",
    "partook": "partake", "proven": "prove", "ran": "run", "rang": "ring",
    "rebuilt": "rebuild", "rent": "rend", "repaid": "repay", "ridden": "ride",
    "risen": "rise", "rode": "ride", "rose": "rise", "rung": "ring",
    "said": "say", "sang": "sing", "sank": "sink", "sat": "sit", "saw": "see",
    "sawn": "saw", "seen": "see", "sent": "send", "shaken": "shake",
    "shook": "shake", "shone": "shine", "shorn": "shear", "shot": "shoot",
    "shown": "show", "shrank": "shrink", "shrunk": "shrink", "shrunken": "shrink",
    "slain": "slay", "slept": "sleep", "slew": "slay", "slid": "slide",
    "slidden": "slide", "slung": "sling", "slunk": "slink", "smelt": "smell",
    "smitten": "smite", "smote": "smite", "sold": "sell", "sought": "seek",
    "sown": "sow", "spat": "spit", "sped": "speed", "spelt": "spell",
    "spent": "spend", "spilt": "spill", "spoke": "speak", "spoken": "speak",
    "sprang": "spring", "sprung": "spring", "spun": "spin", "stolen": "steal",
    "stole": "steal", "stood": "stand", "strewed": "strew", "strewn": "strew",
    "stridden": "stride", "striven": "strive", "strode": "stride",
    "strove": "strive", "struck": "strike", "stricken": "strike",
    "strung": "string", "stuck": "stick", "stung": "sting", "stank": "stink",
    "stunk": "stink", "sung": "sing", "sunk": "sink", "sunken": "sink",
    "swam": "swim", "swept": "sweep", "swollen": "swell", "swore": "swear",
    "sworn": "swear", "swum": "swim", "swung": "swing", "taken": "take",
    "taught": "teach", "teeth": "tooth", "thought": "think", "threw": "throw",
    "thriven": "thrive", "throve": "thrive", "thrown": "throw", "told": "tell",
    "took": "take", "tore": "tear", "torn": "tear", "trod": "tread",
    "trodden": "tread", "understood": "understand", "undertook": "undertake",
    "undertaken": "undertake", "underwent": "undergo", "undergone": "undergo",
    "undid": "undo", "undone": "undo", "unwound": "unwind", "upheld": "uphold",
    "was": "be", "were": "be", "went": "go", "wept": "weep", "withdrawn": "withdraw",
    "withdrew": "withdraw", "withheld": "withhold", "withstood": "withstand",
    "woke": "wake", "woken": "wake", "women": "woman", "won": "win",
    "wore": "wear", "worn": "wear", "wove": "weave", "woven": "weave",
    "written": "write", "wrote": "write", "wrung": "wring",
    # Common irregular/classical plurals
    "analyses": "analysis", "axes": "axis", "bases": "basis", "cacti": "cactus",
    "crises": "crisis", "criteria": "criterion", "data": "datum",
    "diagnoses": "diagnosis", "foci": "focus", "fungi": "fungus",
    "hypotheses": "hypothesis", "indices": "index", "larvae": "larva",
    "matrices": "matrix", "media": "medium", "memoranda": "memorandum",
    "nuclei": "nucleus", "oases": "oasis", "parentheses": "parenthesis",
    "phenomena": "phenomenon", "radii": "radius", "stimuli": "stimulus",
    "strata": "stratum", "synopses": "synopsis", "theses": "thesis",
    "vertebrae": "vertebra", "vertices": "vertex", "vortices": "vortex",
    "leaves": "leaf", "knives": "knife", "wives": "wife", "lives": "life",
    "wolves": "wolf", "thieves": "thief", "shelves": "shelf", "halves": "half",
    "calves": "calf", "elves": "elf", "loaves": "loaf", "sheaves": "sheaf",
}

# Suffixes strongly correlated with B2+/C1/C2 literary & academic vocabulary
ADVANCED_SUFFIXES = (
    "ious", "eous", "uous", "acity", "icity", "itude", "escent", "escence",
    "esque", "ocracy", "ology", "phobia", "philia", "cide", "ferous", "vorous",
    "loquent", "loquy", "morphic", "pathy", "scribe", "script", "tude",
    "aneous", "itious", "acious", "icious", "ocious", "ulent", "atory",
    "itory", "ality", "ibility", "ability", "ification", "ization", "isation",
    "ment", "ance", "ence", "ancy", "ency", "ible", "able", "ive", "ous",
)

TIER1_WORDS = frozenset(w.lower() for w in TIER1_RAW.split() if w.strip())
TIER2_WORDS = frozenset(w.lower() for w in TIER2_RAW.split() if w.strip()) | TIER1_WORDS
