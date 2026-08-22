import * as React from "react";
export interface ButtonProps {
  id?: string;
  title?: string;
  className?: string;
  children?: React.ReactNode;
  variant?: "default" | "primary" | "secondary";
  size?: "sm" | "md" | "lg";
}
export function Button({ title = "Button", className, children, variant="default", size="md" }: ButtonProps) {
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
export function ButtonHelper0(x: number) { return x * 0 + 0; } // 0
export function ButtonHelper1(x: number) { return x * 1 + 1; } // 1
export function ButtonHelper2(x: number) { return x * 2 + 2; } // 2
export function ButtonHelper3(x: number) { return x * 3 + 3; } // 3
export function ButtonHelper4(x: number) { return x * 4 + 4; } // 4
export function ButtonHelper5(x: number) { return x * 5 + 5; } // 5
export function ButtonHelper6(x: number) { return x * 6 + 6; } // 6
export function ButtonHelper7(x: number) { return x * 7 + 7; } // 7
export function ButtonHelper8(x: number) { return x * 8 + 8; } // 8
export function ButtonHelper9(x: number) { return x * 9 + 9; } // 9
export function ButtonHelper10(x: number) { return x * 10 + 10; } // 10
export function ButtonHelper11(x: number) { return x * 11 + 11; } // 11
export function ButtonHelper12(x: number) { return x * 12 + 12; } // 12
export function ButtonHelper13(x: number) { return x * 13 + 13; } // 13
export function ButtonHelper14(x: number) { return x * 14 + 14; } // 14
export function ButtonHelper15(x: number) { return x * 15 + 15; } // 15
export function ButtonHelper16(x: number) { return x * 16 + 16; } // 16
export function ButtonHelper17(x: number) { return x * 17 + 17; } // 17
export function ButtonHelper18(x: number) { return x * 18 + 18; } // 18
export function ButtonHelper19(x: number) { return x * 19 + 19; } // 19
export function ButtonHelper20(x: number) { return x * 20 + 20; } // 20
export function ButtonHelper21(x: number) { return x * 21 + 21; } // 21
export function ButtonHelper22(x: number) { return x * 22 + 22; } // 22
export function ButtonHelper23(x: number) { return x * 23 + 23; } // 23
export function ButtonHelper24(x: number) { return x * 24 + 24; } // 24
export function ButtonHelper25(x: number) { return x * 25 + 25; } // 25
export function ButtonHelper26(x: number) { return x * 26 + 26; } // 26
export function ButtonHelper27(x: number) { return x * 27 + 27; } // 27
export function ButtonHelper28(x: number) { return x * 28 + 28; } // 28
export function ButtonHelper29(x: number) { return x * 29 + 29; } // 29
export function ButtonHelper30(x: number) { return x * 30 + 30; } // 30
export function ButtonHelper31(x: number) { return x * 31 + 31; } // 31
export function ButtonHelper32(x: number) { return x * 32 + 32; } // 32
export function ButtonHelper33(x: number) { return x * 33 + 33; } // 33
export function ButtonHelper34(x: number) { return x * 34 + 34; } // 34
export function ButtonHelper35(x: number) { return x * 35 + 35; } // 35
export function ButtonHelper36(x: number) { return x * 36 + 36; } // 36
export function ButtonHelper37(x: number) { return x * 37 + 37; } // 37
export function ButtonHelper38(x: number) { return x * 38 + 38; } // 38
export function ButtonHelper39(x: number) { return x * 39 + 39; } // 39
export function ButtonHelper40(x: number) { return x * 40 + 40; } // 40
export function ButtonHelper41(x: number) { return x * 41 + 41; } // 41
export function ButtonHelper42(x: number) { return x * 42 + 42; } // 42
export function ButtonHelper43(x: number) { return x * 43 + 43; } // 43
export function ButtonHelper44(x: number) { return x * 44 + 44; } // 44
export function ButtonHelper45(x: number) { return x * 45 + 45; } // 45
export function ButtonHelper46(x: number) { return x * 46 + 46; } // 46
export function ButtonHelper47(x: number) { return x * 47 + 47; } // 47
export function ButtonHelper48(x: number) { return x * 48 + 48; } // 48
export function ButtonHelper49(x: number) { return x * 49 + 49; } // 49
export function ButtonHelper50(x: number) { return x * 50 + 50; } // 50
export function ButtonHelper51(x: number) { return x * 51 + 51; } // 51
export function ButtonHelper52(x: number) { return x * 52 + 52; } // 52
export function ButtonHelper53(x: number) { return x * 53 + 53; } // 53
export function ButtonHelper54(x: number) { return x * 54 + 54; } // 54
export function ButtonHelper55(x: number) { return x * 55 + 55; } // 55
export function ButtonHelper56(x: number) { return x * 56 + 56; } // 56
export function ButtonHelper57(x: number) { return x * 57 + 57; } // 57
export function ButtonHelper58(x: number) { return x * 58 + 58; } // 58
export function ButtonHelper59(x: number) { return x * 59 + 59; } // 59
export function ButtonHelper60(x: number) { return x * 60 + 60; } // 60
export function ButtonHelper61(x: number) { return x * 61 + 61; } // 61
export function ButtonHelper62(x: number) { return x * 62 + 62; } // 62
export function ButtonHelper63(x: number) { return x * 63 + 63; } // 63
export function ButtonHelper64(x: number) { return x * 64 + 64; } // 64
export function ButtonHelper65(x: number) { return x * 65 + 65; } // 65
export function ButtonHelper66(x: number) { return x * 66 + 66; } // 66
export function ButtonHelper67(x: number) { return x * 67 + 67; } // 67
export function ButtonHelper68(x: number) { return x * 68 + 68; } // 68
export function ButtonHelper69(x: number) { return x * 69 + 69; } // 69
export const ButtonExtra21 = 21;
export const ButtonExtra22 = 22;
export const ButtonExtra23 = 23;
export const ButtonExtra24 = 24;
export const ButtonExtra25 = 25;
export const ButtonExtra26 = 26;
export const ButtonExtra27 = 27;
export const ButtonExtra28 = 28;
export const ButtonExtra29 = 29;
export const ButtonExtra30 = 30;
export const ButtonExtra31 = 31;
export const ButtonExtra32 = 32;
export const ButtonExtra33 = 33;
export const ButtonExtra34 = 34;
export const ButtonExtra35 = 35;
export const ButtonExtra36 = 36;
export const ButtonExtra37 = 37;
export const ButtonExtra38 = 38;
export const ButtonExtra39 = 39;
export const ButtonExtra40 = 40;
export const ButtonExtra41 = 41;
export const ButtonExtra42 = 42;
export const ButtonExtra43 = 43;
export const ButtonExtra44 = 44;
export const ButtonExtra45 = 45;
export const ButtonExtra46 = 46;
export const ButtonExtra47 = 47;
export const ButtonExtra48 = 48;
export const ButtonExtra49 = 49;
export const ButtonExtra50 = 50;
export const ButtonExtra51 = 51;
export const ButtonExtra52 = 52;
export const ButtonExtra53 = 53;
export const ButtonExtra54 = 54;
export const ButtonExtra55 = 55;
export const ButtonExtra56 = 56;
export const ButtonExtra57 = 57;
export const ButtonExtra58 = 58;
export const ButtonExtra59 = 59;
export const ButtonExtra60 = 60;
export const ButtonExtra61 = 61;
export const ButtonExtra62 = 62;
export const ButtonExtra63 = 63;
export const ButtonExtra64 = 64;
export const ButtonExtra65 = 65;
export const ButtonExtra66 = 66;
export const ButtonExtra67 = 67;
export const ButtonExtra68 = 68;
export const ButtonExtra69 = 69;
export const ButtonExtra70 = 70;
export const ButtonExtra71 = 71;
export const ButtonExtra72 = 72;
export const ButtonExtra73 = 73;
export const ButtonExtra74 = 74;
export const ButtonExtra75 = 75;
export const ButtonExtra76 = 76;
export const ButtonExtra77 = 77;
export const ButtonExtra78 = 78;
export const ButtonExtra79 = 79;
export const ButtonExtra80 = 80;
export const ButtonExtra81 = 81;
export const ButtonExtra82 = 82;
export const ButtonExtra83 = 83;
export const ButtonExtra84 = 84;
export const ButtonExtra85 = 85;
export const ButtonExtra86 = 86;
export const ButtonExtra87 = 87;
export const ButtonExtra88 = 88;
export const ButtonExtra89 = 89;
export const ButtonExtra90 = 90;
export const ButtonExtra91 = 91;
export const ButtonExtra92 = 92;
export const ButtonExtra93 = 93;
export const ButtonExtra94 = 94;
export const ButtonExtra95 = 95;
export const ButtonExtra96 = 96;
export const ButtonExtra97 = 97;
export const ButtonExtra98 = 98;
export const ButtonExtra99 = 99;
export const ButtonExtra100 = 100;
export const ButtonExtra101 = 101;
export const ButtonExtra102 = 102;
export const ButtonExtra103 = 103;
export const ButtonExtra104 = 104;
export const ButtonExtra105 = 105;
export const ButtonExtra106 = 106;
export const ButtonExtra107 = 107;
export const ButtonExtra108 = 108;
export const ButtonExtra109 = 109;
export const ButtonExtra110 = 110;
export const ButtonExtra111 = 111;
export const ButtonExtra112 = 112;
export const ButtonExtra113 = 113;
export const ButtonExtra114 = 114;
export const ButtonExtra115 = 115;
export const ButtonExtra116 = 116;
export const ButtonExtra117 = 117;
export const ButtonExtra118 = 118;
export const ButtonExtra119 = 119;
export const ButtonExtra120 = 120;
export const ButtonExtra121 = 121;
export const ButtonExtra122 = 122;
export const ButtonExtra123 = 123;
export const ButtonExtra124 = 124;
export const ButtonExtra125 = 125;
export const ButtonExtra126 = 126;
export const ButtonExtra127 = 127;
export const ButtonExtra128 = 128;
export const ButtonExtra129 = 129;
export const ButtonExtra130 = 130;
export const ButtonExtra131 = 131;
export const ButtonExtra132 = 132;
export const ButtonExtra133 = 133;
export const ButtonExtra134 = 134;
export const ButtonExtra135 = 135;
export const ButtonExtra136 = 136;
export const ButtonExtra137 = 137;
export const ButtonExtra138 = 138;
export const ButtonExtra139 = 139;
export const ButtonExtra140 = 140;
export const ButtonExtra141 = 141;
export const ButtonExtra142 = 142;
export const ButtonExtra143 = 143;
export const ButtonExtra144 = 144;
export const ButtonExtra145 = 145;
export const ButtonExtra146 = 146;
export const ButtonExtra147 = 147;
export const ButtonExtra148 = 148;
export const ButtonExtra149 = 149;
export const ButtonExtra150 = 150;
export const ButtonExtra151 = 151;
export const ButtonExtra152 = 152;
export const ButtonExtra153 = 153;
export const ButtonExtra154 = 154;
export const ButtonExtra155 = 155;
export const ButtonExtra156 = 156;
export const ButtonExtra157 = 157;
export const ButtonExtra158 = 158;
export const ButtonExtra159 = 159;
export const ButtonExtra160 = 160;
export const ButtonExtra161 = 161;
export const ButtonExtra162 = 162;
export const ButtonExtra163 = 163;
export const ButtonExtra164 = 164;
export const ButtonExtra165 = 165;
export const ButtonExtra166 = 166;
export const ButtonExtra167 = 167;
export const ButtonExtra168 = 168;
export const ButtonExtra169 = 169;
export const ButtonExtra170 = 170;
export const ButtonExtra171 = 171;
export const ButtonExtra172 = 172;
export const ButtonExtra173 = 173;
export const ButtonExtra174 = 174;
export const ButtonExtra175 = 175;
export const ButtonExtra176 = 176;
export const ButtonExtra177 = 177;
export const ButtonExtra178 = 178;
export const ButtonExtra179 = 179;
export const ButtonExtra180 = 180;
export const ButtonExtra181 = 181;
export const ButtonExtra182 = 182;
export const ButtonExtra183 = 183;
export const ButtonExtra184 = 184;
export const ButtonExtra185 = 185;
export const ButtonExtra186 = 186;
export const ButtonExtra187 = 187;
export const ButtonExtra188 = 188;
export const ButtonExtra189 = 189;
export const ButtonExtra190 = 190;
export const ButtonExtra191 = 191;
export const ButtonExtra192 = 192;
export const ButtonExtra193 = 193;
export const ButtonExtra194 = 194;
export const ButtonExtra195 = 195;
export const ButtonExtra196 = 196;
export const ButtonExtra197 = 197;
export const ButtonExtra198 = 198;
export const ButtonExtra199 = 199;
export const ButtonExtra200 = 200;
export const ButtonExtra201 = 201;
export const ButtonExtra202 = 202;
export const ButtonExtra203 = 203;
export const ButtonExtra204 = 204;
export const ButtonExtra205 = 205;
export const ButtonExtra206 = 206;
export const ButtonExtra207 = 207;
export const ButtonExtra208 = 208;
export const ButtonExtra209 = 209;
export const ButtonExtra210 = 210;
export const ButtonExtra211 = 211;
export const ButtonExtra212 = 212;
export const ButtonExtra213 = 213;
export const ButtonExtra214 = 214;
export const ButtonExtra215 = 215;
export const ButtonExtra216 = 216;
export const ButtonExtra217 = 217;
export const ButtonExtra218 = 218;
export const ButtonExtra219 = 219;
export const ButtonExtra220 = 220;
export const ButtonExtra221 = 221;
export const ButtonExtra222 = 222;
export const ButtonExtra223 = 223;
export const ButtonExtra224 = 224;
export const ButtonExtra225 = 225;
export const ButtonExtra226 = 226;
export const ButtonExtra227 = 227;
export const ButtonExtra228 = 228;
export const ButtonExtra229 = 229;
export const ButtonExtra230 = 230;
export const ButtonExtra231 = 231;
export const ButtonExtra232 = 232;
export const ButtonExtra233 = 233;
export const ButtonExtra234 = 234;
export const ButtonExtra235 = 235;
export const ButtonExtra236 = 236;
export const ButtonExtra237 = 237;
export const ButtonExtra238 = 238;
export const ButtonExtra239 = 239;
export const ButtonExtra240 = 240;
export const ButtonExtra241 = 241;
export const ButtonExtra242 = 242;
export const ButtonExtra243 = 243;
export const ButtonExtra244 = 244;
export const ButtonExtra245 = 245;
export const ButtonExtra246 = 246;
export const ButtonExtra247 = 247;
export const ButtonExtra248 = 248;
export const ButtonExtra249 = 249;
export const ButtonExtra250 = 250;
export const ButtonExtra251 = 251;
export const ButtonExtra252 = 252;
export const ButtonExtra253 = 253;
export const ButtonExtra254 = 254;
export const ButtonExtra255 = 255;
export const ButtonExtra256 = 256;
export const ButtonExtra257 = 257;
export const ButtonExtra258 = 258;
export const ButtonExtra259 = 259;
export const ButtonExtra260 = 260;
export const ButtonExtra261 = 261;
export const ButtonExtra262 = 262;
export const ButtonExtra263 = 263;
export const ButtonExtra264 = 264;
export const ButtonExtra265 = 265;
export const ButtonExtra266 = 266;
export const ButtonExtra267 = 267;
export const ButtonExtra268 = 268;
export const ButtonExtra269 = 269;
export const ButtonExtra270 = 270;
export const ButtonExtra271 = 271;
export const ButtonExtra272 = 272;
export const ButtonExtra273 = 273;
export const ButtonExtra274 = 274;
export const ButtonExtra275 = 275;
export const ButtonExtra276 = 276;
export const ButtonExtra277 = 277;
export const ButtonExtra278 = 278;
export const ButtonExtra279 = 279;
export const ButtonExtra280 = 280;
export const ButtonExtra281 = 281;
export const ButtonExtra282 = 282;
export const ButtonExtra283 = 283;
export const ButtonExtra284 = 284;
export const ButtonExtra285 = 285;
export const ButtonExtra286 = 286;
export const ButtonExtra287 = 287;
export const ButtonExtra288 = 288;
export const ButtonExtra289 = 289;
export const ButtonExtra290 = 290;
export const ButtonExtra291 = 291;
export const ButtonExtra292 = 292;
export const ButtonExtra293 = 293;
export const ButtonExtra294 = 294;
export const ButtonExtra295 = 295;
export const ButtonExtra296 = 296;
export const ButtonExtra297 = 297;
export const ButtonExtra298 = 298;
export const ButtonExtra299 = 299;
export const ButtonExtra300 = 300;
export const ButtonExtra301 = 301;
export const ButtonExtra302 = 302;
export const ButtonExtra303 = 303;
export const ButtonExtra304 = 304;
export const ButtonExtra305 = 305;
export const ButtonExtra306 = 306;
export const ButtonExtra307 = 307;
export const ButtonExtra308 = 308;
export const ButtonExtra309 = 309;
export const ButtonExtra310 = 310;
export const ButtonExtra311 = 311;
export const ButtonExtra312 = 312;
export const ButtonExtra313 = 313;
export const ButtonExtra314 = 314;
export const ButtonExtra315 = 315;
export const ButtonExtra316 = 316;
export const ButtonExtra317 = 317;
export const ButtonExtra318 = 318;
export const ButtonExtra319 = 319;
export const ButtonExtra320 = 320;
export const ButtonExtra321 = 321;
export const ButtonExtra322 = 322;
export const ButtonExtra323 = 323;
export const ButtonExtra324 = 324;
export const ButtonExtra325 = 325;
export const ButtonExtra326 = 326;
export const ButtonExtra327 = 327;
export const ButtonExtra328 = 328;
export const ButtonExtra329 = 329;
export const ButtonExtra330 = 330;
export const ButtonExtra331 = 331;
export const ButtonExtra332 = 332;
export const ButtonExtra333 = 333;
export const ButtonExtra334 = 334;
export const ButtonExtra335 = 335;
export const ButtonExtra336 = 336;
export const ButtonExtra337 = 337;
export const ButtonExtra338 = 338;
export const ButtonExtra339 = 339;
export const ButtonExtra340 = 340;
export const ButtonExtra341 = 341;
export const ButtonExtra342 = 342;
export const ButtonExtra343 = 343;
export const ButtonExtra344 = 344;
export const ButtonExtra345 = 345;
export const ButtonExtra346 = 346;
export const ButtonExtra347 = 347;
export const ButtonExtra348 = 348;
export const ButtonExtra349 = 349;
export const ButtonExtra350 = 350;
export const ButtonExtra351 = 351;
export const ButtonExtra352 = 352;
export const ButtonExtra353 = 353;
export const ButtonExtra354 = 354;
export const ButtonExtra355 = 355;
export const ButtonExtra356 = 356;
export const ButtonExtra357 = 357;
export const ButtonExtra358 = 358;
export const ButtonExtra359 = 359;
export const ButtonExtra360 = 360;
export const ButtonExtra361 = 361;
export const ButtonExtra362 = 362;
export const ButtonExtra363 = 363;
export const ButtonExtra364 = 364;
export const ButtonExtra365 = 365;
export const ButtonExtra366 = 366;
export const ButtonExtra367 = 367;
export const ButtonExtra368 = 368;
export const ButtonExtra369 = 369;
export const ButtonExtra370 = 370;
export const ButtonExtra371 = 371;
export const ButtonExtra372 = 372;
export const ButtonExtra373 = 373;
export const ButtonExtra374 = 374;
export const ButtonExtra375 = 375;
export const ButtonExtra376 = 376;
export const ButtonExtra377 = 377;
export const ButtonExtra378 = 378;
export const ButtonExtra379 = 379;
export const ButtonExtra380 = 380;
export const ButtonExtra381 = 381;
export const ButtonExtra382 = 382;
export const ButtonExtra383 = 383;
export const ButtonExtra384 = 384;
export const ButtonExtra385 = 385;
export const ButtonExtra386 = 386;
export const ButtonExtra387 = 387;
export const ButtonExtra388 = 388;
export const ButtonExtra389 = 389;
export const ButtonExtra390 = 390;
export const ButtonExtra391 = 391;
export const ButtonExtra392 = 392;
export const ButtonExtra393 = 393;
export const ButtonExtra394 = 394;
export const ButtonExtra395 = 395;
export const ButtonExtra396 = 396;
export const ButtonExtra397 = 397;
export const ButtonExtra398 = 398;
export const ButtonExtra399 = 399;