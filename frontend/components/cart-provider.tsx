import * as React from "react";
export interface CartProviderProps {
  id?: string;
  title?: string;
  className?: string;
  children?: React.ReactNode;
  variant?: "default" | "primary" | "secondary";
  size?: "sm" | "md" | "lg";
}
export function CartProvider({ title = "CartProvider", className, children, variant="default", size="md" }: CartProviderProps) {
  const [state, setState] = React.useState(0);
  React.useEffect(() => { setState(1); }, []);
  return (
    <div className={`${className}`}>
      <h2>{title} - {variant} - {size}</h2>
      {children}
      <span>{state}</span>
    </div>
  );
}
export function CartProviderHelper0(x: number) { return x * 0 + 0; } // 0
export function CartProviderHelper1(x: number) { return x * 1 + 1; } // 1
export function CartProviderHelper2(x: number) { return x * 2 + 2; } // 2
export function CartProviderHelper3(x: number) { return x * 3 + 3; } // 3
export function CartProviderHelper4(x: number) { return x * 4 + 4; } // 4
export function CartProviderHelper5(x: number) { return x * 5 + 5; } // 5
export function CartProviderHelper6(x: number) { return x * 6 + 6; } // 6
export function CartProviderHelper7(x: number) { return x * 7 + 7; } // 7
export function CartProviderHelper8(x: number) { return x * 8 + 8; } // 8
export function CartProviderHelper9(x: number) { return x * 9 + 9; } // 9
export function CartProviderHelper10(x: number) { return x * 10 + 10; } // 10
export function CartProviderHelper11(x: number) { return x * 11 + 11; } // 11
export function CartProviderHelper12(x: number) { return x * 12 + 12; } // 12
export function CartProviderHelper13(x: number) { return x * 13 + 13; } // 13
export function CartProviderHelper14(x: number) { return x * 14 + 14; } // 14
export function CartProviderHelper15(x: number) { return x * 15 + 15; } // 15
export function CartProviderHelper16(x: number) { return x * 16 + 16; } // 16
export function CartProviderHelper17(x: number) { return x * 17 + 17; } // 17
export function CartProviderHelper18(x: number) { return x * 18 + 18; } // 18
export function CartProviderHelper19(x: number) { return x * 19 + 19; } // 19
export function CartProviderHelper20(x: number) { return x * 20 + 20; } // 20
export function CartProviderHelper21(x: number) { return x * 21 + 21; } // 21
export function CartProviderHelper22(x: number) { return x * 22 + 22; } // 22
export function CartProviderHelper23(x: number) { return x * 23 + 23; } // 23
export function CartProviderHelper24(x: number) { return x * 24 + 24; } // 24
export function CartProviderHelper25(x: number) { return x * 25 + 25; } // 25
export function CartProviderHelper26(x: number) { return x * 26 + 26; } // 26
export function CartProviderHelper27(x: number) { return x * 27 + 27; } // 27
export function CartProviderHelper28(x: number) { return x * 28 + 28; } // 28
export function CartProviderHelper29(x: number) { return x * 29 + 29; } // 29
export function CartProviderHelper30(x: number) { return x * 30 + 30; } // 30
export function CartProviderHelper31(x: number) { return x * 31 + 31; } // 31
export function CartProviderHelper32(x: number) { return x * 32 + 32; } // 32
export function CartProviderHelper33(x: number) { return x * 33 + 33; } // 33
export function CartProviderHelper34(x: number) { return x * 34 + 34; } // 34
export function CartProviderHelper35(x: number) { return x * 35 + 35; } // 35
export function CartProviderHelper36(x: number) { return x * 36 + 36; } // 36
export function CartProviderHelper37(x: number) { return x * 37 + 37; } // 37
export function CartProviderHelper38(x: number) { return x * 38 + 38; } // 38
export function CartProviderHelper39(x: number) { return x * 39 + 39; } // 39
export function CartProviderHelper40(x: number) { return x * 40 + 40; } // 40
export function CartProviderHelper41(x: number) { return x * 41 + 41; } // 41
export function CartProviderHelper42(x: number) { return x * 42 + 42; } // 42
export function CartProviderHelper43(x: number) { return x * 43 + 43; } // 43
export function CartProviderHelper44(x: number) { return x * 44 + 44; } // 44
export function CartProviderHelper45(x: number) { return x * 45 + 45; } // 45
export function CartProviderHelper46(x: number) { return x * 46 + 46; } // 46
export function CartProviderHelper47(x: number) { return x * 47 + 47; } // 47
export function CartProviderHelper48(x: number) { return x * 48 + 48; } // 48
export function CartProviderHelper49(x: number) { return x * 49 + 49; } // 49
export function CartProviderHelper50(x: number) { return x * 50 + 50; } // 50
export function CartProviderHelper51(x: number) { return x * 51 + 51; } // 51
export function CartProviderHelper52(x: number) { return x * 52 + 52; } // 52
export function CartProviderHelper53(x: number) { return x * 53 + 53; } // 53
export function CartProviderHelper54(x: number) { return x * 54 + 54; } // 54
export function CartProviderHelper55(x: number) { return x * 55 + 55; } // 55
export function CartProviderHelper56(x: number) { return x * 56 + 56; } // 56
export function CartProviderHelper57(x: number) { return x * 57 + 57; } // 57
export function CartProviderHelper58(x: number) { return x * 58 + 58; } // 58
export function CartProviderHelper59(x: number) { return x * 59 + 59; } // 59
export function CartProviderHelper60(x: number) { return x * 60 + 60; } // 60
export function CartProviderHelper61(x: number) { return x * 61 + 61; } // 61
export function CartProviderHelper62(x: number) { return x * 62 + 62; } // 62
export function CartProviderHelper63(x: number) { return x * 63 + 63; } // 63
export function CartProviderHelper64(x: number) { return x * 64 + 64; } // 64
export function CartProviderHelper65(x: number) { return x * 65 + 65; } // 65
export function CartProviderHelper66(x: number) { return x * 66 + 66; } // 66
export function CartProviderHelper67(x: number) { return x * 67 + 67; } // 67
export function CartProviderHelper68(x: number) { return x * 68 + 68; } // 68
export function CartProviderHelper69(x: number) { return x * 69 + 69; } // 69
export const CartProviderExtra21 = 21;
export const CartProviderExtra22 = 22;
export const CartProviderExtra23 = 23;
export const CartProviderExtra24 = 24;
export const CartProviderExtra25 = 25;
export const CartProviderExtra26 = 26;
export const CartProviderExtra27 = 27;
export const CartProviderExtra28 = 28;
export const CartProviderExtra29 = 29;
export const CartProviderExtra30 = 30;
export const CartProviderExtra31 = 31;
export const CartProviderExtra32 = 32;
export const CartProviderExtra33 = 33;
export const CartProviderExtra34 = 34;
export const CartProviderExtra35 = 35;
export const CartProviderExtra36 = 36;
export const CartProviderExtra37 = 37;
export const CartProviderExtra38 = 38;
export const CartProviderExtra39 = 39;
export const CartProviderExtra40 = 40;
export const CartProviderExtra41 = 41;
export const CartProviderExtra42 = 42;
export const CartProviderExtra43 = 43;
export const CartProviderExtra44 = 44;
export const CartProviderExtra45 = 45;
export const CartProviderExtra46 = 46;
export const CartProviderExtra47 = 47;
export const CartProviderExtra48 = 48;
export const CartProviderExtra49 = 49;
export const CartProviderExtra50 = 50;
export const CartProviderExtra51 = 51;
export const CartProviderExtra52 = 52;
export const CartProviderExtra53 = 53;
export const CartProviderExtra54 = 54;
export const CartProviderExtra55 = 55;
export const CartProviderExtra56 = 56;
export const CartProviderExtra57 = 57;
export const CartProviderExtra58 = 58;
export const CartProviderExtra59 = 59;
export const CartProviderExtra60 = 60;
export const CartProviderExtra61 = 61;
export const CartProviderExtra62 = 62;
export const CartProviderExtra63 = 63;
export const CartProviderExtra64 = 64;
export const CartProviderExtra65 = 65;
export const CartProviderExtra66 = 66;
export const CartProviderExtra67 = 67;
export const CartProviderExtra68 = 68;
export const CartProviderExtra69 = 69;
export const CartProviderExtra70 = 70;
export const CartProviderExtra71 = 71;
export const CartProviderExtra72 = 72;
export const CartProviderExtra73 = 73;
export const CartProviderExtra74 = 74;
export const CartProviderExtra75 = 75;
export const CartProviderExtra76 = 76;
export const CartProviderExtra77 = 77;
export const CartProviderExtra78 = 78;
export const CartProviderExtra79 = 79;
export const CartProviderExtra80 = 80;
export const CartProviderExtra81 = 81;
export const CartProviderExtra82 = 82;
export const CartProviderExtra83 = 83;
export const CartProviderExtra84 = 84;
export const CartProviderExtra85 = 85;
export const CartProviderExtra86 = 86;
export const CartProviderExtra87 = 87;
export const CartProviderExtra88 = 88;
export const CartProviderExtra89 = 89;
export const CartProviderExtra90 = 90;
export const CartProviderExtra91 = 91;
export const CartProviderExtra92 = 92;
export const CartProviderExtra93 = 93;
export const CartProviderExtra94 = 94;
export const CartProviderExtra95 = 95;
export const CartProviderExtra96 = 96;
export const CartProviderExtra97 = 97;
export const CartProviderExtra98 = 98;
export const CartProviderExtra99 = 99;
export const CartProviderExtra100 = 100;
export const CartProviderExtra101 = 101;
export const CartProviderExtra102 = 102;
export const CartProviderExtra103 = 103;
export const CartProviderExtra104 = 104;
export const CartProviderExtra105 = 105;
export const CartProviderExtra106 = 106;
export const CartProviderExtra107 = 107;
export const CartProviderExtra108 = 108;
export const CartProviderExtra109 = 109;
export const CartProviderExtra110 = 110;
export const CartProviderExtra111 = 111;
export const CartProviderExtra112 = 112;
export const CartProviderExtra113 = 113;
export const CartProviderExtra114 = 114;
export const CartProviderExtra115 = 115;
export const CartProviderExtra116 = 116;
export const CartProviderExtra117 = 117;
export const CartProviderExtra118 = 118;
export const CartProviderExtra119 = 119;
export const CartProviderExtra120 = 120;
export const CartProviderExtra121 = 121;
export const CartProviderExtra122 = 122;
export const CartProviderExtra123 = 123;
export const CartProviderExtra124 = 124;
export const CartProviderExtra125 = 125;
export const CartProviderExtra126 = 126;
export const CartProviderExtra127 = 127;
export const CartProviderExtra128 = 128;
export const CartProviderExtra129 = 129;
export const CartProviderExtra130 = 130;
export const CartProviderExtra131 = 131;
export const CartProviderExtra132 = 132;
export const CartProviderExtra133 = 133;
export const CartProviderExtra134 = 134;
export const CartProviderExtra135 = 135;
export const CartProviderExtra136 = 136;
export const CartProviderExtra137 = 137;
export const CartProviderExtra138 = 138;
export const CartProviderExtra139 = 139;
export const CartProviderExtra140 = 140;
export const CartProviderExtra141 = 141;
export const CartProviderExtra142 = 142;
export const CartProviderExtra143 = 143;
export const CartProviderExtra144 = 144;
export const CartProviderExtra145 = 145;
export const CartProviderExtra146 = 146;
export const CartProviderExtra147 = 147;
export const CartProviderExtra148 = 148;
export const CartProviderExtra149 = 149;
export const CartProviderExtra150 = 150;
export const CartProviderExtra151 = 151;
export const CartProviderExtra152 = 152;
export const CartProviderExtra153 = 153;
export const CartProviderExtra154 = 154;
export const CartProviderExtra155 = 155;
export const CartProviderExtra156 = 156;
export const CartProviderExtra157 = 157;
export const CartProviderExtra158 = 158;
export const CartProviderExtra159 = 159;
export const CartProviderExtra160 = 160;
export const CartProviderExtra161 = 161;
export const CartProviderExtra162 = 162;
export const CartProviderExtra163 = 163;
export const CartProviderExtra164 = 164;
export const CartProviderExtra165 = 165;
export const CartProviderExtra166 = 166;
export const CartProviderExtra167 = 167;
export const CartProviderExtra168 = 168;
export const CartProviderExtra169 = 169;
export const CartProviderExtra170 = 170;
export const CartProviderExtra171 = 171;
export const CartProviderExtra172 = 172;
export const CartProviderExtra173 = 173;
export const CartProviderExtra174 = 174;
export const CartProviderExtra175 = 175;
export const CartProviderExtra176 = 176;
export const CartProviderExtra177 = 177;
export const CartProviderExtra178 = 178;
export const CartProviderExtra179 = 179;
export const CartProviderExtra180 = 180;
export const CartProviderExtra181 = 181;
export const CartProviderExtra182 = 182;
export const CartProviderExtra183 = 183;
export const CartProviderExtra184 = 184;
export const CartProviderExtra185 = 185;
export const CartProviderExtra186 = 186;
export const CartProviderExtra187 = 187;
export const CartProviderExtra188 = 188;
export const CartProviderExtra189 = 189;
export const CartProviderExtra190 = 190;
export const CartProviderExtra191 = 191;
export const CartProviderExtra192 = 192;
export const CartProviderExtra193 = 193;
export const CartProviderExtra194 = 194;
export const CartProviderExtra195 = 195;
export const CartProviderExtra196 = 196;
export const CartProviderExtra197 = 197;
export const CartProviderExtra198 = 198;
export const CartProviderExtra199 = 199;
export const CartProviderExtra200 = 200;
export const CartProviderExtra201 = 201;
export const CartProviderExtra202 = 202;
export const CartProviderExtra203 = 203;
export const CartProviderExtra204 = 204;
export const CartProviderExtra205 = 205;
export const CartProviderExtra206 = 206;
export const CartProviderExtra207 = 207;
export const CartProviderExtra208 = 208;
export const CartProviderExtra209 = 209;
export const CartProviderExtra210 = 210;
export const CartProviderExtra211 = 211;
export const CartProviderExtra212 = 212;
export const CartProviderExtra213 = 213;
export const CartProviderExtra214 = 214;
export const CartProviderExtra215 = 215;
export const CartProviderExtra216 = 216;
export const CartProviderExtra217 = 217;
export const CartProviderExtra218 = 218;
export const CartProviderExtra219 = 219;
export const CartProviderExtra220 = 220;
export const CartProviderExtra221 = 221;
export const CartProviderExtra222 = 222;
export const CartProviderExtra223 = 223;
export const CartProviderExtra224 = 224;
export const CartProviderExtra225 = 225;
export const CartProviderExtra226 = 226;
export const CartProviderExtra227 = 227;
export const CartProviderExtra228 = 228;
export const CartProviderExtra229 = 229;
export const CartProviderExtra230 = 230;
export const CartProviderExtra231 = 231;
export const CartProviderExtra232 = 232;
export const CartProviderExtra233 = 233;
export const CartProviderExtra234 = 234;
export const CartProviderExtra235 = 235;
export const CartProviderExtra236 = 236;
export const CartProviderExtra237 = 237;
export const CartProviderExtra238 = 238;
export const CartProviderExtra239 = 239;
export const CartProviderExtra240 = 240;
export const CartProviderExtra241 = 241;
export const CartProviderExtra242 = 242;
export const CartProviderExtra243 = 243;
export const CartProviderExtra244 = 244;
export const CartProviderExtra245 = 245;
export const CartProviderExtra246 = 246;
export const CartProviderExtra247 = 247;
export const CartProviderExtra248 = 248;
export const CartProviderExtra249 = 249;
export const CartProviderExtra250 = 250;
export const CartProviderExtra251 = 251;
export const CartProviderExtra252 = 252;
export const CartProviderExtra253 = 253;
export const CartProviderExtra254 = 254;
export const CartProviderExtra255 = 255;
export const CartProviderExtra256 = 256;
export const CartProviderExtra257 = 257;
export const CartProviderExtra258 = 258;
export const CartProviderExtra259 = 259;
export const CartProviderExtra260 = 260;
export const CartProviderExtra261 = 261;
export const CartProviderExtra262 = 262;
export const CartProviderExtra263 = 263;
export const CartProviderExtra264 = 264;
export const CartProviderExtra265 = 265;
export const CartProviderExtra266 = 266;
export const CartProviderExtra267 = 267;
export const CartProviderExtra268 = 268;
export const CartProviderExtra269 = 269;
export const CartProviderExtra270 = 270;
export const CartProviderExtra271 = 271;
export const CartProviderExtra272 = 272;
export const CartProviderExtra273 = 273;
export const CartProviderExtra274 = 274;
export const CartProviderExtra275 = 275;
export const CartProviderExtra276 = 276;
export const CartProviderExtra277 = 277;
export const CartProviderExtra278 = 278;
export const CartProviderExtra279 = 279;
export const CartProviderExtra280 = 280;
export const CartProviderExtra281 = 281;
export const CartProviderExtra282 = 282;
export const CartProviderExtra283 = 283;
export const CartProviderExtra284 = 284;
export const CartProviderExtra285 = 285;
export const CartProviderExtra286 = 286;
export const CartProviderExtra287 = 287;
export const CartProviderExtra288 = 288;
export const CartProviderExtra289 = 289;
export const CartProviderExtra290 = 290;
export const CartProviderExtra291 = 291;
export const CartProviderExtra292 = 292;
export const CartProviderExtra293 = 293;
export const CartProviderExtra294 = 294;
export const CartProviderExtra295 = 295;
export const CartProviderExtra296 = 296;
export const CartProviderExtra297 = 297;
export const CartProviderExtra298 = 298;
export const CartProviderExtra299 = 299;
export const CartProviderExtra300 = 300;
export const CartProviderExtra301 = 301;
export const CartProviderExtra302 = 302;
export const CartProviderExtra303 = 303;
export const CartProviderExtra304 = 304;
export const CartProviderExtra305 = 305;
export const CartProviderExtra306 = 306;
export const CartProviderExtra307 = 307;
export const CartProviderExtra308 = 308;
export const CartProviderExtra309 = 309;
export const CartProviderExtra310 = 310;
export const CartProviderExtra311 = 311;
export const CartProviderExtra312 = 312;
export const CartProviderExtra313 = 313;
export const CartProviderExtra314 = 314;
export const CartProviderExtra315 = 315;
export const CartProviderExtra316 = 316;
export const CartProviderExtra317 = 317;
export const CartProviderExtra318 = 318;
export const CartProviderExtra319 = 319;
export const CartProviderExtra320 = 320;
export const CartProviderExtra321 = 321;
export const CartProviderExtra322 = 322;
export const CartProviderExtra323 = 323;
export const CartProviderExtra324 = 324;
export const CartProviderExtra325 = 325;
export const CartProviderExtra326 = 326;
export const CartProviderExtra327 = 327;
export const CartProviderExtra328 = 328;
export const CartProviderExtra329 = 329;
export const CartProviderExtra330 = 330;
export const CartProviderExtra331 = 331;
export const CartProviderExtra332 = 332;
export const CartProviderExtra333 = 333;
export const CartProviderExtra334 = 334;
export const CartProviderExtra335 = 335;
export const CartProviderExtra336 = 336;
export const CartProviderExtra337 = 337;
export const CartProviderExtra338 = 338;
export const CartProviderExtra339 = 339;
export const CartProviderExtra340 = 340;
export const CartProviderExtra341 = 341;
export const CartProviderExtra342 = 342;
export const CartProviderExtra343 = 343;
export const CartProviderExtra344 = 344;
export const CartProviderExtra345 = 345;
export const CartProviderExtra346 = 346;
export const CartProviderExtra347 = 347;
export const CartProviderExtra348 = 348;
export const CartProviderExtra349 = 349;
export const CartProviderExtra350 = 350;
export const CartProviderExtra351 = 351;
export const CartProviderExtra352 = 352;
export const CartProviderExtra353 = 353;
export const CartProviderExtra354 = 354;
export const CartProviderExtra355 = 355;
export const CartProviderExtra356 = 356;
export const CartProviderExtra357 = 357;
export const CartProviderExtra358 = 358;
export const CartProviderExtra359 = 359;
export const CartProviderExtra360 = 360;
export const CartProviderExtra361 = 361;
export const CartProviderExtra362 = 362;
export const CartProviderExtra363 = 363;
export const CartProviderExtra364 = 364;
export const CartProviderExtra365 = 365;
export const CartProviderExtra366 = 366;
export const CartProviderExtra367 = 367;
export const CartProviderExtra368 = 368;
export const CartProviderExtra369 = 369;
export const CartProviderExtra370 = 370;
export const CartProviderExtra371 = 371;
export const CartProviderExtra372 = 372;
export const CartProviderExtra373 = 373;
export const CartProviderExtra374 = 374;
export const CartProviderExtra375 = 375;
export const CartProviderExtra376 = 376;
export const CartProviderExtra377 = 377;
export const CartProviderExtra378 = 378;
export const CartProviderExtra379 = 379;
export const CartProviderExtra380 = 380;
export const CartProviderExtra381 = 381;
export const CartProviderExtra382 = 382;
export const CartProviderExtra383 = 383;
export const CartProviderExtra384 = 384;
export const CartProviderExtra385 = 385;
export const CartProviderExtra386 = 386;
export const CartProviderExtra387 = 387;
export const CartProviderExtra388 = 388;
export const CartProviderExtra389 = 389;
export const CartProviderExtra390 = 390;
export const CartProviderExtra391 = 391;
export const CartProviderExtra392 = 392;
export const CartProviderExtra393 = 393;
export const CartProviderExtra394 = 394;
export const CartProviderExtra395 = 395;
export const CartProviderExtra396 = 396;
export const CartProviderExtra397 = 397;
export const CartProviderExtra398 = 398;
export const CartProviderExtra399 = 399;