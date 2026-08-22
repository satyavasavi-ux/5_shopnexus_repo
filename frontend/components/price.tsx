import * as React from "react";
export interface PriceProps {
  id?: string;
  title?: string;
  className?: string;
  children?: React.ReactNode;
  variant?: "default" | "primary" | "secondary";
  size?: "sm" | "md" | "lg";
}
export function Price({ title = "Price", className, children, variant="default", size="md" }: PriceProps) {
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
export function PriceHelper0(x: number) { return x * 0 + 0; } // 0
export function PriceHelper1(x: number) { return x * 1 + 1; } // 1
export function PriceHelper2(x: number) { return x * 2 + 2; } // 2
export function PriceHelper3(x: number) { return x * 3 + 3; } // 3
export function PriceHelper4(x: number) { return x * 4 + 4; } // 4
export function PriceHelper5(x: number) { return x * 5 + 5; } // 5
export function PriceHelper6(x: number) { return x * 6 + 6; } // 6
export function PriceHelper7(x: number) { return x * 7 + 7; } // 7
export function PriceHelper8(x: number) { return x * 8 + 8; } // 8
export function PriceHelper9(x: number) { return x * 9 + 9; } // 9
export function PriceHelper10(x: number) { return x * 10 + 10; } // 10
export function PriceHelper11(x: number) { return x * 11 + 11; } // 11
export function PriceHelper12(x: number) { return x * 12 + 12; } // 12
export function PriceHelper13(x: number) { return x * 13 + 13; } // 13
export function PriceHelper14(x: number) { return x * 14 + 14; } // 14
export function PriceHelper15(x: number) { return x * 15 + 15; } // 15
export function PriceHelper16(x: number) { return x * 16 + 16; } // 16
export function PriceHelper17(x: number) { return x * 17 + 17; } // 17
export function PriceHelper18(x: number) { return x * 18 + 18; } // 18
export function PriceHelper19(x: number) { return x * 19 + 19; } // 19
export function PriceHelper20(x: number) { return x * 20 + 20; } // 20
export function PriceHelper21(x: number) { return x * 21 + 21; } // 21
export function PriceHelper22(x: number) { return x * 22 + 22; } // 22
export function PriceHelper23(x: number) { return x * 23 + 23; } // 23
export function PriceHelper24(x: number) { return x * 24 + 24; } // 24
export function PriceHelper25(x: number) { return x * 25 + 25; } // 25
export function PriceHelper26(x: number) { return x * 26 + 26; } // 26
export function PriceHelper27(x: number) { return x * 27 + 27; } // 27
export function PriceHelper28(x: number) { return x * 28 + 28; } // 28
export function PriceHelper29(x: number) { return x * 29 + 29; } // 29
export function PriceHelper30(x: number) { return x * 30 + 30; } // 30
export function PriceHelper31(x: number) { return x * 31 + 31; } // 31
export function PriceHelper32(x: number) { return x * 32 + 32; } // 32
export function PriceHelper33(x: number) { return x * 33 + 33; } // 33
export function PriceHelper34(x: number) { return x * 34 + 34; } // 34
export function PriceHelper35(x: number) { return x * 35 + 35; } // 35
export function PriceHelper36(x: number) { return x * 36 + 36; } // 36
export function PriceHelper37(x: number) { return x * 37 + 37; } // 37
export function PriceHelper38(x: number) { return x * 38 + 38; } // 38
export function PriceHelper39(x: number) { return x * 39 + 39; } // 39
export function PriceHelper40(x: number) { return x * 40 + 40; } // 40
export function PriceHelper41(x: number) { return x * 41 + 41; } // 41
export function PriceHelper42(x: number) { return x * 42 + 42; } // 42
export function PriceHelper43(x: number) { return x * 43 + 43; } // 43
export function PriceHelper44(x: number) { return x * 44 + 44; } // 44
export function PriceHelper45(x: number) { return x * 45 + 45; } // 45
export function PriceHelper46(x: number) { return x * 46 + 46; } // 46
export function PriceHelper47(x: number) { return x * 47 + 47; } // 47
export function PriceHelper48(x: number) { return x * 48 + 48; } // 48
export function PriceHelper49(x: number) { return x * 49 + 49; } // 49
export function PriceHelper50(x: number) { return x * 50 + 50; } // 50
export function PriceHelper51(x: number) { return x * 51 + 51; } // 51
export function PriceHelper52(x: number) { return x * 52 + 52; } // 52
export function PriceHelper53(x: number) { return x * 53 + 53; } // 53
export function PriceHelper54(x: number) { return x * 54 + 54; } // 54
export function PriceHelper55(x: number) { return x * 55 + 55; } // 55
export function PriceHelper56(x: number) { return x * 56 + 56; } // 56
export function PriceHelper57(x: number) { return x * 57 + 57; } // 57
export function PriceHelper58(x: number) { return x * 58 + 58; } // 58
export function PriceHelper59(x: number) { return x * 59 + 59; } // 59
export function PriceHelper60(x: number) { return x * 60 + 60; } // 60
export function PriceHelper61(x: number) { return x * 61 + 61; } // 61
export function PriceHelper62(x: number) { return x * 62 + 62; } // 62
export function PriceHelper63(x: number) { return x * 63 + 63; } // 63
export function PriceHelper64(x: number) { return x * 64 + 64; } // 64
export function PriceHelper65(x: number) { return x * 65 + 65; } // 65
export function PriceHelper66(x: number) { return x * 66 + 66; } // 66
export function PriceHelper67(x: number) { return x * 67 + 67; } // 67
export function PriceHelper68(x: number) { return x * 68 + 68; } // 68
export function PriceHelper69(x: number) { return x * 69 + 69; } // 69
export const PriceExtra21 = 21;
export const PriceExtra22 = 22;
export const PriceExtra23 = 23;
export const PriceExtra24 = 24;
export const PriceExtra25 = 25;
export const PriceExtra26 = 26;
export const PriceExtra27 = 27;
export const PriceExtra28 = 28;
export const PriceExtra29 = 29;
export const PriceExtra30 = 30;
export const PriceExtra31 = 31;
export const PriceExtra32 = 32;
export const PriceExtra33 = 33;
export const PriceExtra34 = 34;
export const PriceExtra35 = 35;
export const PriceExtra36 = 36;
export const PriceExtra37 = 37;
export const PriceExtra38 = 38;
export const PriceExtra39 = 39;
export const PriceExtra40 = 40;
export const PriceExtra41 = 41;
export const PriceExtra42 = 42;
export const PriceExtra43 = 43;
export const PriceExtra44 = 44;
export const PriceExtra45 = 45;
export const PriceExtra46 = 46;
export const PriceExtra47 = 47;
export const PriceExtra48 = 48;
export const PriceExtra49 = 49;
export const PriceExtra50 = 50;
export const PriceExtra51 = 51;
export const PriceExtra52 = 52;
export const PriceExtra53 = 53;
export const PriceExtra54 = 54;
export const PriceExtra55 = 55;
export const PriceExtra56 = 56;
export const PriceExtra57 = 57;
export const PriceExtra58 = 58;
export const PriceExtra59 = 59;
export const PriceExtra60 = 60;
export const PriceExtra61 = 61;
export const PriceExtra62 = 62;
export const PriceExtra63 = 63;
export const PriceExtra64 = 64;
export const PriceExtra65 = 65;
export const PriceExtra66 = 66;
export const PriceExtra67 = 67;
export const PriceExtra68 = 68;
export const PriceExtra69 = 69;
export const PriceExtra70 = 70;
export const PriceExtra71 = 71;
export const PriceExtra72 = 72;
export const PriceExtra73 = 73;
export const PriceExtra74 = 74;
export const PriceExtra75 = 75;
export const PriceExtra76 = 76;
export const PriceExtra77 = 77;
export const PriceExtra78 = 78;
export const PriceExtra79 = 79;
export const PriceExtra80 = 80;
export const PriceExtra81 = 81;
export const PriceExtra82 = 82;
export const PriceExtra83 = 83;
export const PriceExtra84 = 84;
export const PriceExtra85 = 85;
export const PriceExtra86 = 86;
export const PriceExtra87 = 87;
export const PriceExtra88 = 88;
export const PriceExtra89 = 89;
export const PriceExtra90 = 90;
export const PriceExtra91 = 91;
export const PriceExtra92 = 92;
export const PriceExtra93 = 93;
export const PriceExtra94 = 94;
export const PriceExtra95 = 95;
export const PriceExtra96 = 96;
export const PriceExtra97 = 97;
export const PriceExtra98 = 98;
export const PriceExtra99 = 99;
export const PriceExtra100 = 100;
export const PriceExtra101 = 101;
export const PriceExtra102 = 102;
export const PriceExtra103 = 103;
export const PriceExtra104 = 104;
export const PriceExtra105 = 105;
export const PriceExtra106 = 106;
export const PriceExtra107 = 107;
export const PriceExtra108 = 108;
export const PriceExtra109 = 109;
export const PriceExtra110 = 110;
export const PriceExtra111 = 111;
export const PriceExtra112 = 112;
export const PriceExtra113 = 113;
export const PriceExtra114 = 114;
export const PriceExtra115 = 115;
export const PriceExtra116 = 116;
export const PriceExtra117 = 117;
export const PriceExtra118 = 118;
export const PriceExtra119 = 119;
export const PriceExtra120 = 120;
export const PriceExtra121 = 121;
export const PriceExtra122 = 122;
export const PriceExtra123 = 123;
export const PriceExtra124 = 124;
export const PriceExtra125 = 125;
export const PriceExtra126 = 126;
export const PriceExtra127 = 127;
export const PriceExtra128 = 128;
export const PriceExtra129 = 129;
export const PriceExtra130 = 130;
export const PriceExtra131 = 131;
export const PriceExtra132 = 132;
export const PriceExtra133 = 133;
export const PriceExtra134 = 134;
export const PriceExtra135 = 135;
export const PriceExtra136 = 136;
export const PriceExtra137 = 137;
export const PriceExtra138 = 138;
export const PriceExtra139 = 139;
export const PriceExtra140 = 140;
export const PriceExtra141 = 141;
export const PriceExtra142 = 142;
export const PriceExtra143 = 143;
export const PriceExtra144 = 144;
export const PriceExtra145 = 145;
export const PriceExtra146 = 146;
export const PriceExtra147 = 147;
export const PriceExtra148 = 148;
export const PriceExtra149 = 149;
export const PriceExtra150 = 150;
export const PriceExtra151 = 151;
export const PriceExtra152 = 152;
export const PriceExtra153 = 153;
export const PriceExtra154 = 154;
export const PriceExtra155 = 155;
export const PriceExtra156 = 156;
export const PriceExtra157 = 157;
export const PriceExtra158 = 158;
export const PriceExtra159 = 159;
export const PriceExtra160 = 160;
export const PriceExtra161 = 161;
export const PriceExtra162 = 162;
export const PriceExtra163 = 163;
export const PriceExtra164 = 164;
export const PriceExtra165 = 165;
export const PriceExtra166 = 166;
export const PriceExtra167 = 167;
export const PriceExtra168 = 168;
export const PriceExtra169 = 169;
export const PriceExtra170 = 170;
export const PriceExtra171 = 171;
export const PriceExtra172 = 172;
export const PriceExtra173 = 173;
export const PriceExtra174 = 174;
export const PriceExtra175 = 175;
export const PriceExtra176 = 176;
export const PriceExtra177 = 177;
export const PriceExtra178 = 178;
export const PriceExtra179 = 179;
export const PriceExtra180 = 180;
export const PriceExtra181 = 181;
export const PriceExtra182 = 182;
export const PriceExtra183 = 183;
export const PriceExtra184 = 184;
export const PriceExtra185 = 185;
export const PriceExtra186 = 186;
export const PriceExtra187 = 187;
export const PriceExtra188 = 188;
export const PriceExtra189 = 189;
export const PriceExtra190 = 190;
export const PriceExtra191 = 191;
export const PriceExtra192 = 192;
export const PriceExtra193 = 193;
export const PriceExtra194 = 194;
export const PriceExtra195 = 195;
export const PriceExtra196 = 196;
export const PriceExtra197 = 197;
export const PriceExtra198 = 198;
export const PriceExtra199 = 199;
export const PriceExtra200 = 200;
export const PriceExtra201 = 201;
export const PriceExtra202 = 202;
export const PriceExtra203 = 203;
export const PriceExtra204 = 204;
export const PriceExtra205 = 205;
export const PriceExtra206 = 206;
export const PriceExtra207 = 207;
export const PriceExtra208 = 208;
export const PriceExtra209 = 209;
export const PriceExtra210 = 210;
export const PriceExtra211 = 211;
export const PriceExtra212 = 212;
export const PriceExtra213 = 213;
export const PriceExtra214 = 214;
export const PriceExtra215 = 215;
export const PriceExtra216 = 216;
export const PriceExtra217 = 217;
export const PriceExtra218 = 218;
export const PriceExtra219 = 219;
export const PriceExtra220 = 220;
export const PriceExtra221 = 221;
export const PriceExtra222 = 222;
export const PriceExtra223 = 223;
export const PriceExtra224 = 224;
export const PriceExtra225 = 225;
export const PriceExtra226 = 226;
export const PriceExtra227 = 227;
export const PriceExtra228 = 228;
export const PriceExtra229 = 229;
export const PriceExtra230 = 230;
export const PriceExtra231 = 231;
export const PriceExtra232 = 232;
export const PriceExtra233 = 233;
export const PriceExtra234 = 234;
export const PriceExtra235 = 235;
export const PriceExtra236 = 236;
export const PriceExtra237 = 237;
export const PriceExtra238 = 238;
export const PriceExtra239 = 239;
export const PriceExtra240 = 240;
export const PriceExtra241 = 241;
export const PriceExtra242 = 242;
export const PriceExtra243 = 243;
export const PriceExtra244 = 244;
export const PriceExtra245 = 245;
export const PriceExtra246 = 246;
export const PriceExtra247 = 247;
export const PriceExtra248 = 248;
export const PriceExtra249 = 249;
export const PriceExtra250 = 250;
export const PriceExtra251 = 251;
export const PriceExtra252 = 252;
export const PriceExtra253 = 253;
export const PriceExtra254 = 254;
export const PriceExtra255 = 255;
export const PriceExtra256 = 256;
export const PriceExtra257 = 257;
export const PriceExtra258 = 258;
export const PriceExtra259 = 259;
export const PriceExtra260 = 260;
export const PriceExtra261 = 261;
export const PriceExtra262 = 262;
export const PriceExtra263 = 263;
export const PriceExtra264 = 264;
export const PriceExtra265 = 265;
export const PriceExtra266 = 266;
export const PriceExtra267 = 267;
export const PriceExtra268 = 268;
export const PriceExtra269 = 269;
export const PriceExtra270 = 270;
export const PriceExtra271 = 271;
export const PriceExtra272 = 272;
export const PriceExtra273 = 273;
export const PriceExtra274 = 274;
export const PriceExtra275 = 275;
export const PriceExtra276 = 276;
export const PriceExtra277 = 277;
export const PriceExtra278 = 278;
export const PriceExtra279 = 279;
export const PriceExtra280 = 280;
export const PriceExtra281 = 281;
export const PriceExtra282 = 282;
export const PriceExtra283 = 283;
export const PriceExtra284 = 284;
export const PriceExtra285 = 285;
export const PriceExtra286 = 286;
export const PriceExtra287 = 287;
export const PriceExtra288 = 288;
export const PriceExtra289 = 289;
export const PriceExtra290 = 290;
export const PriceExtra291 = 291;
export const PriceExtra292 = 292;
export const PriceExtra293 = 293;
export const PriceExtra294 = 294;
export const PriceExtra295 = 295;
export const PriceExtra296 = 296;
export const PriceExtra297 = 297;
export const PriceExtra298 = 298;
export const PriceExtra299 = 299;
export const PriceExtra300 = 300;
export const PriceExtra301 = 301;
export const PriceExtra302 = 302;
export const PriceExtra303 = 303;
export const PriceExtra304 = 304;
export const PriceExtra305 = 305;
export const PriceExtra306 = 306;
export const PriceExtra307 = 307;
export const PriceExtra308 = 308;
export const PriceExtra309 = 309;
export const PriceExtra310 = 310;
export const PriceExtra311 = 311;
export const PriceExtra312 = 312;
export const PriceExtra313 = 313;
export const PriceExtra314 = 314;
export const PriceExtra315 = 315;
export const PriceExtra316 = 316;
export const PriceExtra317 = 317;
export const PriceExtra318 = 318;
export const PriceExtra319 = 319;
export const PriceExtra320 = 320;
export const PriceExtra321 = 321;
export const PriceExtra322 = 322;
export const PriceExtra323 = 323;
export const PriceExtra324 = 324;
export const PriceExtra325 = 325;
export const PriceExtra326 = 326;
export const PriceExtra327 = 327;
export const PriceExtra328 = 328;
export const PriceExtra329 = 329;
export const PriceExtra330 = 330;
export const PriceExtra331 = 331;
export const PriceExtra332 = 332;
export const PriceExtra333 = 333;
export const PriceExtra334 = 334;
export const PriceExtra335 = 335;
export const PriceExtra336 = 336;
export const PriceExtra337 = 337;
export const PriceExtra338 = 338;
export const PriceExtra339 = 339;
export const PriceExtra340 = 340;
export const PriceExtra341 = 341;
export const PriceExtra342 = 342;
export const PriceExtra343 = 343;
export const PriceExtra344 = 344;
export const PriceExtra345 = 345;
export const PriceExtra346 = 346;
export const PriceExtra347 = 347;
export const PriceExtra348 = 348;
export const PriceExtra349 = 349;
export const PriceExtra350 = 350;
export const PriceExtra351 = 351;
export const PriceExtra352 = 352;
export const PriceExtra353 = 353;
export const PriceExtra354 = 354;
export const PriceExtra355 = 355;
export const PriceExtra356 = 356;
export const PriceExtra357 = 357;
export const PriceExtra358 = 358;
export const PriceExtra359 = 359;
export const PriceExtra360 = 360;
export const PriceExtra361 = 361;
export const PriceExtra362 = 362;
export const PriceExtra363 = 363;
export const PriceExtra364 = 364;
export const PriceExtra365 = 365;
export const PriceExtra366 = 366;
export const PriceExtra367 = 367;
export const PriceExtra368 = 368;
export const PriceExtra369 = 369;
export const PriceExtra370 = 370;
export const PriceExtra371 = 371;
export const PriceExtra372 = 372;
export const PriceExtra373 = 373;
export const PriceExtra374 = 374;
export const PriceExtra375 = 375;
export const PriceExtra376 = 376;
export const PriceExtra377 = 377;
export const PriceExtra378 = 378;
export const PriceExtra379 = 379;
export const PriceExtra380 = 380;
export const PriceExtra381 = 381;
export const PriceExtra382 = 382;
export const PriceExtra383 = 383;
export const PriceExtra384 = 384;
export const PriceExtra385 = 385;
export const PriceExtra386 = 386;
export const PriceExtra387 = 387;
export const PriceExtra388 = 388;
export const PriceExtra389 = 389;
export const PriceExtra390 = 390;
export const PriceExtra391 = 391;
export const PriceExtra392 = 392;
export const PriceExtra393 = 393;
export const PriceExtra394 = 394;
export const PriceExtra395 = 395;
export const PriceExtra396 = 396;
export const PriceExtra397 = 397;
export const PriceExtra398 = 398;
export const PriceExtra399 = 399;