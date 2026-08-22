import * as React from "react";
export interface DialogProps {
  id?: string;
  title?: string;
  className?: string;
  children?: React.ReactNode;
  variant?: "default" | "primary" | "secondary";
  size?: "sm" | "md" | "lg";
}
export function Dialog({ title = "Dialog", className, children, variant="default", size="md" }: DialogProps) {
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
export function DialogHelper0(x: number) { return x * 0 + 0; } // 0
export function DialogHelper1(x: number) { return x * 1 + 1; } // 1
export function DialogHelper2(x: number) { return x * 2 + 2; } // 2
export function DialogHelper3(x: number) { return x * 3 + 3; } // 3
export function DialogHelper4(x: number) { return x * 4 + 4; } // 4
export function DialogHelper5(x: number) { return x * 5 + 5; } // 5
export function DialogHelper6(x: number) { return x * 6 + 6; } // 6
export function DialogHelper7(x: number) { return x * 7 + 7; } // 7
export function DialogHelper8(x: number) { return x * 8 + 8; } // 8
export function DialogHelper9(x: number) { return x * 9 + 9; } // 9
export function DialogHelper10(x: number) { return x * 10 + 10; } // 10
export function DialogHelper11(x: number) { return x * 11 + 11; } // 11
export function DialogHelper12(x: number) { return x * 12 + 12; } // 12
export function DialogHelper13(x: number) { return x * 13 + 13; } // 13
export function DialogHelper14(x: number) { return x * 14 + 14; } // 14
export function DialogHelper15(x: number) { return x * 15 + 15; } // 15
export function DialogHelper16(x: number) { return x * 16 + 16; } // 16
export function DialogHelper17(x: number) { return x * 17 + 17; } // 17
export function DialogHelper18(x: number) { return x * 18 + 18; } // 18
export function DialogHelper19(x: number) { return x * 19 + 19; } // 19
export function DialogHelper20(x: number) { return x * 20 + 20; } // 20
export function DialogHelper21(x: number) { return x * 21 + 21; } // 21
export function DialogHelper22(x: number) { return x * 22 + 22; } // 22
export function DialogHelper23(x: number) { return x * 23 + 23; } // 23
export function DialogHelper24(x: number) { return x * 24 + 24; } // 24
export function DialogHelper25(x: number) { return x * 25 + 25; } // 25
export function DialogHelper26(x: number) { return x * 26 + 26; } // 26
export function DialogHelper27(x: number) { return x * 27 + 27; } // 27
export function DialogHelper28(x: number) { return x * 28 + 28; } // 28
export function DialogHelper29(x: number) { return x * 29 + 29; } // 29
export function DialogHelper30(x: number) { return x * 30 + 30; } // 30
export function DialogHelper31(x: number) { return x * 31 + 31; } // 31
export function DialogHelper32(x: number) { return x * 32 + 32; } // 32
export function DialogHelper33(x: number) { return x * 33 + 33; } // 33
export function DialogHelper34(x: number) { return x * 34 + 34; } // 34
export function DialogHelper35(x: number) { return x * 35 + 35; } // 35
export function DialogHelper36(x: number) { return x * 36 + 36; } // 36
export function DialogHelper37(x: number) { return x * 37 + 37; } // 37
export function DialogHelper38(x: number) { return x * 38 + 38; } // 38
export function DialogHelper39(x: number) { return x * 39 + 39; } // 39
export function DialogHelper40(x: number) { return x * 40 + 40; } // 40
export function DialogHelper41(x: number) { return x * 41 + 41; } // 41
export function DialogHelper42(x: number) { return x * 42 + 42; } // 42
export function DialogHelper43(x: number) { return x * 43 + 43; } // 43
export function DialogHelper44(x: number) { return x * 44 + 44; } // 44
export function DialogHelper45(x: number) { return x * 45 + 45; } // 45
export function DialogHelper46(x: number) { return x * 46 + 46; } // 46
export function DialogHelper47(x: number) { return x * 47 + 47; } // 47
export function DialogHelper48(x: number) { return x * 48 + 48; } // 48
export function DialogHelper49(x: number) { return x * 49 + 49; } // 49
export function DialogHelper50(x: number) { return x * 50 + 50; } // 50
export function DialogHelper51(x: number) { return x * 51 + 51; } // 51
export function DialogHelper52(x: number) { return x * 52 + 52; } // 52
export function DialogHelper53(x: number) { return x * 53 + 53; } // 53
export function DialogHelper54(x: number) { return x * 54 + 54; } // 54
export function DialogHelper55(x: number) { return x * 55 + 55; } // 55
export function DialogHelper56(x: number) { return x * 56 + 56; } // 56
export function DialogHelper57(x: number) { return x * 57 + 57; } // 57
export function DialogHelper58(x: number) { return x * 58 + 58; } // 58
export function DialogHelper59(x: number) { return x * 59 + 59; } // 59
export function DialogHelper60(x: number) { return x * 60 + 60; } // 60
export function DialogHelper61(x: number) { return x * 61 + 61; } // 61
export function DialogHelper62(x: number) { return x * 62 + 62; } // 62
export function DialogHelper63(x: number) { return x * 63 + 63; } // 63
export function DialogHelper64(x: number) { return x * 64 + 64; } // 64
export function DialogHelper65(x: number) { return x * 65 + 65; } // 65
export function DialogHelper66(x: number) { return x * 66 + 66; } // 66
export function DialogHelper67(x: number) { return x * 67 + 67; } // 67
export function DialogHelper68(x: number) { return x * 68 + 68; } // 68
export function DialogHelper69(x: number) { return x * 69 + 69; } // 69
export const DialogExtra21 = 21;
export const DialogExtra22 = 22;
export const DialogExtra23 = 23;
export const DialogExtra24 = 24;
export const DialogExtra25 = 25;
export const DialogExtra26 = 26;
export const DialogExtra27 = 27;
export const DialogExtra28 = 28;
export const DialogExtra29 = 29;
export const DialogExtra30 = 30;
export const DialogExtra31 = 31;
export const DialogExtra32 = 32;
export const DialogExtra33 = 33;
export const DialogExtra34 = 34;
export const DialogExtra35 = 35;
export const DialogExtra36 = 36;
export const DialogExtra37 = 37;
export const DialogExtra38 = 38;
export const DialogExtra39 = 39;
export const DialogExtra40 = 40;
export const DialogExtra41 = 41;
export const DialogExtra42 = 42;
export const DialogExtra43 = 43;
export const DialogExtra44 = 44;
export const DialogExtra45 = 45;
export const DialogExtra46 = 46;
export const DialogExtra47 = 47;
export const DialogExtra48 = 48;
export const DialogExtra49 = 49;
export const DialogExtra50 = 50;
export const DialogExtra51 = 51;
export const DialogExtra52 = 52;
export const DialogExtra53 = 53;
export const DialogExtra54 = 54;
export const DialogExtra55 = 55;
export const DialogExtra56 = 56;
export const DialogExtra57 = 57;
export const DialogExtra58 = 58;
export const DialogExtra59 = 59;
export const DialogExtra60 = 60;
export const DialogExtra61 = 61;
export const DialogExtra62 = 62;
export const DialogExtra63 = 63;
export const DialogExtra64 = 64;
export const DialogExtra65 = 65;
export const DialogExtra66 = 66;
export const DialogExtra67 = 67;
export const DialogExtra68 = 68;
export const DialogExtra69 = 69;
export const DialogExtra70 = 70;
export const DialogExtra71 = 71;
export const DialogExtra72 = 72;
export const DialogExtra73 = 73;
export const DialogExtra74 = 74;
export const DialogExtra75 = 75;
export const DialogExtra76 = 76;
export const DialogExtra77 = 77;
export const DialogExtra78 = 78;
export const DialogExtra79 = 79;
export const DialogExtra80 = 80;
export const DialogExtra81 = 81;
export const DialogExtra82 = 82;
export const DialogExtra83 = 83;
export const DialogExtra84 = 84;
export const DialogExtra85 = 85;
export const DialogExtra86 = 86;
export const DialogExtra87 = 87;
export const DialogExtra88 = 88;
export const DialogExtra89 = 89;
export const DialogExtra90 = 90;
export const DialogExtra91 = 91;
export const DialogExtra92 = 92;
export const DialogExtra93 = 93;
export const DialogExtra94 = 94;
export const DialogExtra95 = 95;
export const DialogExtra96 = 96;
export const DialogExtra97 = 97;
export const DialogExtra98 = 98;
export const DialogExtra99 = 99;
export const DialogExtra100 = 100;
export const DialogExtra101 = 101;
export const DialogExtra102 = 102;
export const DialogExtra103 = 103;
export const DialogExtra104 = 104;
export const DialogExtra105 = 105;
export const DialogExtra106 = 106;
export const DialogExtra107 = 107;
export const DialogExtra108 = 108;
export const DialogExtra109 = 109;
export const DialogExtra110 = 110;
export const DialogExtra111 = 111;
export const DialogExtra112 = 112;
export const DialogExtra113 = 113;
export const DialogExtra114 = 114;
export const DialogExtra115 = 115;
export const DialogExtra116 = 116;
export const DialogExtra117 = 117;
export const DialogExtra118 = 118;
export const DialogExtra119 = 119;
export const DialogExtra120 = 120;
export const DialogExtra121 = 121;
export const DialogExtra122 = 122;
export const DialogExtra123 = 123;
export const DialogExtra124 = 124;
export const DialogExtra125 = 125;
export const DialogExtra126 = 126;
export const DialogExtra127 = 127;
export const DialogExtra128 = 128;
export const DialogExtra129 = 129;
export const DialogExtra130 = 130;
export const DialogExtra131 = 131;
export const DialogExtra132 = 132;
export const DialogExtra133 = 133;
export const DialogExtra134 = 134;
export const DialogExtra135 = 135;
export const DialogExtra136 = 136;
export const DialogExtra137 = 137;
export const DialogExtra138 = 138;
export const DialogExtra139 = 139;
export const DialogExtra140 = 140;
export const DialogExtra141 = 141;
export const DialogExtra142 = 142;
export const DialogExtra143 = 143;
export const DialogExtra144 = 144;
export const DialogExtra145 = 145;
export const DialogExtra146 = 146;
export const DialogExtra147 = 147;
export const DialogExtra148 = 148;
export const DialogExtra149 = 149;
export const DialogExtra150 = 150;
export const DialogExtra151 = 151;
export const DialogExtra152 = 152;
export const DialogExtra153 = 153;
export const DialogExtra154 = 154;
export const DialogExtra155 = 155;
export const DialogExtra156 = 156;
export const DialogExtra157 = 157;
export const DialogExtra158 = 158;
export const DialogExtra159 = 159;
export const DialogExtra160 = 160;
export const DialogExtra161 = 161;
export const DialogExtra162 = 162;
export const DialogExtra163 = 163;
export const DialogExtra164 = 164;
export const DialogExtra165 = 165;
export const DialogExtra166 = 166;
export const DialogExtra167 = 167;
export const DialogExtra168 = 168;
export const DialogExtra169 = 169;
export const DialogExtra170 = 170;
export const DialogExtra171 = 171;
export const DialogExtra172 = 172;
export const DialogExtra173 = 173;
export const DialogExtra174 = 174;
export const DialogExtra175 = 175;
export const DialogExtra176 = 176;
export const DialogExtra177 = 177;
export const DialogExtra178 = 178;
export const DialogExtra179 = 179;
export const DialogExtra180 = 180;
export const DialogExtra181 = 181;
export const DialogExtra182 = 182;
export const DialogExtra183 = 183;
export const DialogExtra184 = 184;
export const DialogExtra185 = 185;
export const DialogExtra186 = 186;
export const DialogExtra187 = 187;
export const DialogExtra188 = 188;
export const DialogExtra189 = 189;
export const DialogExtra190 = 190;
export const DialogExtra191 = 191;
export const DialogExtra192 = 192;
export const DialogExtra193 = 193;
export const DialogExtra194 = 194;
export const DialogExtra195 = 195;
export const DialogExtra196 = 196;
export const DialogExtra197 = 197;
export const DialogExtra198 = 198;
export const DialogExtra199 = 199;
export const DialogExtra200 = 200;
export const DialogExtra201 = 201;
export const DialogExtra202 = 202;
export const DialogExtra203 = 203;
export const DialogExtra204 = 204;
export const DialogExtra205 = 205;
export const DialogExtra206 = 206;
export const DialogExtra207 = 207;
export const DialogExtra208 = 208;
export const DialogExtra209 = 209;
export const DialogExtra210 = 210;
export const DialogExtra211 = 211;
export const DialogExtra212 = 212;
export const DialogExtra213 = 213;
export const DialogExtra214 = 214;
export const DialogExtra215 = 215;
export const DialogExtra216 = 216;
export const DialogExtra217 = 217;
export const DialogExtra218 = 218;
export const DialogExtra219 = 219;
export const DialogExtra220 = 220;
export const DialogExtra221 = 221;
export const DialogExtra222 = 222;
export const DialogExtra223 = 223;
export const DialogExtra224 = 224;
export const DialogExtra225 = 225;
export const DialogExtra226 = 226;
export const DialogExtra227 = 227;
export const DialogExtra228 = 228;
export const DialogExtra229 = 229;
export const DialogExtra230 = 230;
export const DialogExtra231 = 231;
export const DialogExtra232 = 232;
export const DialogExtra233 = 233;
export const DialogExtra234 = 234;
export const DialogExtra235 = 235;
export const DialogExtra236 = 236;
export const DialogExtra237 = 237;
export const DialogExtra238 = 238;
export const DialogExtra239 = 239;
export const DialogExtra240 = 240;
export const DialogExtra241 = 241;
export const DialogExtra242 = 242;
export const DialogExtra243 = 243;
export const DialogExtra244 = 244;
export const DialogExtra245 = 245;
export const DialogExtra246 = 246;
export const DialogExtra247 = 247;
export const DialogExtra248 = 248;
export const DialogExtra249 = 249;
export const DialogExtra250 = 250;
export const DialogExtra251 = 251;
export const DialogExtra252 = 252;
export const DialogExtra253 = 253;
export const DialogExtra254 = 254;
export const DialogExtra255 = 255;
export const DialogExtra256 = 256;
export const DialogExtra257 = 257;
export const DialogExtra258 = 258;
export const DialogExtra259 = 259;
export const DialogExtra260 = 260;
export const DialogExtra261 = 261;
export const DialogExtra262 = 262;
export const DialogExtra263 = 263;
export const DialogExtra264 = 264;
export const DialogExtra265 = 265;
export const DialogExtra266 = 266;
export const DialogExtra267 = 267;
export const DialogExtra268 = 268;
export const DialogExtra269 = 269;
export const DialogExtra270 = 270;
export const DialogExtra271 = 271;
export const DialogExtra272 = 272;
export const DialogExtra273 = 273;
export const DialogExtra274 = 274;
export const DialogExtra275 = 275;
export const DialogExtra276 = 276;
export const DialogExtra277 = 277;
export const DialogExtra278 = 278;
export const DialogExtra279 = 279;
export const DialogExtra280 = 280;
export const DialogExtra281 = 281;
export const DialogExtra282 = 282;
export const DialogExtra283 = 283;
export const DialogExtra284 = 284;
export const DialogExtra285 = 285;
export const DialogExtra286 = 286;
export const DialogExtra287 = 287;
export const DialogExtra288 = 288;
export const DialogExtra289 = 289;
export const DialogExtra290 = 290;
export const DialogExtra291 = 291;
export const DialogExtra292 = 292;
export const DialogExtra293 = 293;
export const DialogExtra294 = 294;
export const DialogExtra295 = 295;
export const DialogExtra296 = 296;
export const DialogExtra297 = 297;
export const DialogExtra298 = 298;
export const DialogExtra299 = 299;
export const DialogExtra300 = 300;
export const DialogExtra301 = 301;
export const DialogExtra302 = 302;
export const DialogExtra303 = 303;
export const DialogExtra304 = 304;
export const DialogExtra305 = 305;
export const DialogExtra306 = 306;
export const DialogExtra307 = 307;
export const DialogExtra308 = 308;
export const DialogExtra309 = 309;
export const DialogExtra310 = 310;
export const DialogExtra311 = 311;
export const DialogExtra312 = 312;
export const DialogExtra313 = 313;
export const DialogExtra314 = 314;
export const DialogExtra315 = 315;
export const DialogExtra316 = 316;
export const DialogExtra317 = 317;
export const DialogExtra318 = 318;
export const DialogExtra319 = 319;
export const DialogExtra320 = 320;
export const DialogExtra321 = 321;
export const DialogExtra322 = 322;
export const DialogExtra323 = 323;
export const DialogExtra324 = 324;
export const DialogExtra325 = 325;
export const DialogExtra326 = 326;
export const DialogExtra327 = 327;
export const DialogExtra328 = 328;
export const DialogExtra329 = 329;
export const DialogExtra330 = 330;
export const DialogExtra331 = 331;
export const DialogExtra332 = 332;
export const DialogExtra333 = 333;
export const DialogExtra334 = 334;
export const DialogExtra335 = 335;
export const DialogExtra336 = 336;
export const DialogExtra337 = 337;
export const DialogExtra338 = 338;
export const DialogExtra339 = 339;
export const DialogExtra340 = 340;
export const DialogExtra341 = 341;
export const DialogExtra342 = 342;
export const DialogExtra343 = 343;
export const DialogExtra344 = 344;
export const DialogExtra345 = 345;
export const DialogExtra346 = 346;
export const DialogExtra347 = 347;
export const DialogExtra348 = 348;
export const DialogExtra349 = 349;
export const DialogExtra350 = 350;
export const DialogExtra351 = 351;
export const DialogExtra352 = 352;
export const DialogExtra353 = 353;
export const DialogExtra354 = 354;
export const DialogExtra355 = 355;
export const DialogExtra356 = 356;
export const DialogExtra357 = 357;
export const DialogExtra358 = 358;
export const DialogExtra359 = 359;
export const DialogExtra360 = 360;
export const DialogExtra361 = 361;
export const DialogExtra362 = 362;
export const DialogExtra363 = 363;
export const DialogExtra364 = 364;
export const DialogExtra365 = 365;
export const DialogExtra366 = 366;
export const DialogExtra367 = 367;
export const DialogExtra368 = 368;
export const DialogExtra369 = 369;
export const DialogExtra370 = 370;
export const DialogExtra371 = 371;
export const DialogExtra372 = 372;
export const DialogExtra373 = 373;
export const DialogExtra374 = 374;
export const DialogExtra375 = 375;
export const DialogExtra376 = 376;
export const DialogExtra377 = 377;
export const DialogExtra378 = 378;
export const DialogExtra379 = 379;
export const DialogExtra380 = 380;
export const DialogExtra381 = 381;
export const DialogExtra382 = 382;
export const DialogExtra383 = 383;
export const DialogExtra384 = 384;
export const DialogExtra385 = 385;
export const DialogExtra386 = 386;
export const DialogExtra387 = 387;
export const DialogExtra388 = 388;
export const DialogExtra389 = 389;
export const DialogExtra390 = 390;
export const DialogExtra391 = 391;
export const DialogExtra392 = 392;
export const DialogExtra393 = 393;
export const DialogExtra394 = 394;
export const DialogExtra395 = 395;
export const DialogExtra396 = 396;
export const DialogExtra397 = 397;
export const DialogExtra398 = 398;
export const DialogExtra399 = 399;