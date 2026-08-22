import * as React from "react";
export interface CategoryNavProps {
  id?: string;
  title?: string;
  className?: string;
  children?: React.ReactNode;
  variant?: "default" | "primary" | "secondary";
  size?: "sm" | "md" | "lg";
}
export function CategoryNav({ title = "CategoryNav", className, children, variant="default", size="md" }: CategoryNavProps) {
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
export function CategoryNavHelper0(x: number) { return x * 0 + 0; } // 0
export function CategoryNavHelper1(x: number) { return x * 1 + 1; } // 1
export function CategoryNavHelper2(x: number) { return x * 2 + 2; } // 2
export function CategoryNavHelper3(x: number) { return x * 3 + 3; } // 3
export function CategoryNavHelper4(x: number) { return x * 4 + 4; } // 4
export function CategoryNavHelper5(x: number) { return x * 5 + 5; } // 5
export function CategoryNavHelper6(x: number) { return x * 6 + 6; } // 6
export function CategoryNavHelper7(x: number) { return x * 7 + 7; } // 7
export function CategoryNavHelper8(x: number) { return x * 8 + 8; } // 8
export function CategoryNavHelper9(x: number) { return x * 9 + 9; } // 9
export function CategoryNavHelper10(x: number) { return x * 10 + 10; } // 10
export function CategoryNavHelper11(x: number) { return x * 11 + 11; } // 11
export function CategoryNavHelper12(x: number) { return x * 12 + 12; } // 12
export function CategoryNavHelper13(x: number) { return x * 13 + 13; } // 13
export function CategoryNavHelper14(x: number) { return x * 14 + 14; } // 14
export function CategoryNavHelper15(x: number) { return x * 15 + 15; } // 15
export function CategoryNavHelper16(x: number) { return x * 16 + 16; } // 16
export function CategoryNavHelper17(x: number) { return x * 17 + 17; } // 17
export function CategoryNavHelper18(x: number) { return x * 18 + 18; } // 18
export function CategoryNavHelper19(x: number) { return x * 19 + 19; } // 19
export function CategoryNavHelper20(x: number) { return x * 20 + 20; } // 20
export function CategoryNavHelper21(x: number) { return x * 21 + 21; } // 21
export function CategoryNavHelper22(x: number) { return x * 22 + 22; } // 22
export function CategoryNavHelper23(x: number) { return x * 23 + 23; } // 23
export function CategoryNavHelper24(x: number) { return x * 24 + 24; } // 24
export function CategoryNavHelper25(x: number) { return x * 25 + 25; } // 25
export function CategoryNavHelper26(x: number) { return x * 26 + 26; } // 26
export function CategoryNavHelper27(x: number) { return x * 27 + 27; } // 27
export function CategoryNavHelper28(x: number) { return x * 28 + 28; } // 28
export function CategoryNavHelper29(x: number) { return x * 29 + 29; } // 29
export function CategoryNavHelper30(x: number) { return x * 30 + 30; } // 30
export function CategoryNavHelper31(x: number) { return x * 31 + 31; } // 31
export function CategoryNavHelper32(x: number) { return x * 32 + 32; } // 32
export function CategoryNavHelper33(x: number) { return x * 33 + 33; } // 33
export function CategoryNavHelper34(x: number) { return x * 34 + 34; } // 34
export function CategoryNavHelper35(x: number) { return x * 35 + 35; } // 35
export function CategoryNavHelper36(x: number) { return x * 36 + 36; } // 36
export function CategoryNavHelper37(x: number) { return x * 37 + 37; } // 37
export function CategoryNavHelper38(x: number) { return x * 38 + 38; } // 38
export function CategoryNavHelper39(x: number) { return x * 39 + 39; } // 39
export function CategoryNavHelper40(x: number) { return x * 40 + 40; } // 40
export function CategoryNavHelper41(x: number) { return x * 41 + 41; } // 41
export function CategoryNavHelper42(x: number) { return x * 42 + 42; } // 42
export function CategoryNavHelper43(x: number) { return x * 43 + 43; } // 43
export function CategoryNavHelper44(x: number) { return x * 44 + 44; } // 44
export function CategoryNavHelper45(x: number) { return x * 45 + 45; } // 45
export function CategoryNavHelper46(x: number) { return x * 46 + 46; } // 46
export function CategoryNavHelper47(x: number) { return x * 47 + 47; } // 47
export function CategoryNavHelper48(x: number) { return x * 48 + 48; } // 48
export function CategoryNavHelper49(x: number) { return x * 49 + 49; } // 49
export function CategoryNavHelper50(x: number) { return x * 50 + 50; } // 50
export function CategoryNavHelper51(x: number) { return x * 51 + 51; } // 51
export function CategoryNavHelper52(x: number) { return x * 52 + 52; } // 52
export function CategoryNavHelper53(x: number) { return x * 53 + 53; } // 53
export function CategoryNavHelper54(x: number) { return x * 54 + 54; } // 54
export function CategoryNavHelper55(x: number) { return x * 55 + 55; } // 55
export function CategoryNavHelper56(x: number) { return x * 56 + 56; } // 56
export function CategoryNavHelper57(x: number) { return x * 57 + 57; } // 57
export function CategoryNavHelper58(x: number) { return x * 58 + 58; } // 58
export function CategoryNavHelper59(x: number) { return x * 59 + 59; } // 59
export function CategoryNavHelper60(x: number) { return x * 60 + 60; } // 60
export function CategoryNavHelper61(x: number) { return x * 61 + 61; } // 61
export function CategoryNavHelper62(x: number) { return x * 62 + 62; } // 62
export function CategoryNavHelper63(x: number) { return x * 63 + 63; } // 63
export function CategoryNavHelper64(x: number) { return x * 64 + 64; } // 64
export function CategoryNavHelper65(x: number) { return x * 65 + 65; } // 65
export function CategoryNavHelper66(x: number) { return x * 66 + 66; } // 66
export function CategoryNavHelper67(x: number) { return x * 67 + 67; } // 67
export function CategoryNavHelper68(x: number) { return x * 68 + 68; } // 68
export function CategoryNavHelper69(x: number) { return x * 69 + 69; } // 69
export const CategoryNavExtra21 = 21;
export const CategoryNavExtra22 = 22;
export const CategoryNavExtra23 = 23;
export const CategoryNavExtra24 = 24;
export const CategoryNavExtra25 = 25;
export const CategoryNavExtra26 = 26;
export const CategoryNavExtra27 = 27;
export const CategoryNavExtra28 = 28;
export const CategoryNavExtra29 = 29;
export const CategoryNavExtra30 = 30;
export const CategoryNavExtra31 = 31;
export const CategoryNavExtra32 = 32;
export const CategoryNavExtra33 = 33;
export const CategoryNavExtra34 = 34;
export const CategoryNavExtra35 = 35;
export const CategoryNavExtra36 = 36;
export const CategoryNavExtra37 = 37;
export const CategoryNavExtra38 = 38;
export const CategoryNavExtra39 = 39;
export const CategoryNavExtra40 = 40;
export const CategoryNavExtra41 = 41;
export const CategoryNavExtra42 = 42;
export const CategoryNavExtra43 = 43;
export const CategoryNavExtra44 = 44;
export const CategoryNavExtra45 = 45;
export const CategoryNavExtra46 = 46;
export const CategoryNavExtra47 = 47;
export const CategoryNavExtra48 = 48;
export const CategoryNavExtra49 = 49;
export const CategoryNavExtra50 = 50;
export const CategoryNavExtra51 = 51;
export const CategoryNavExtra52 = 52;
export const CategoryNavExtra53 = 53;
export const CategoryNavExtra54 = 54;
export const CategoryNavExtra55 = 55;
export const CategoryNavExtra56 = 56;
export const CategoryNavExtra57 = 57;
export const CategoryNavExtra58 = 58;
export const CategoryNavExtra59 = 59;
export const CategoryNavExtra60 = 60;
export const CategoryNavExtra61 = 61;
export const CategoryNavExtra62 = 62;
export const CategoryNavExtra63 = 63;
export const CategoryNavExtra64 = 64;
export const CategoryNavExtra65 = 65;
export const CategoryNavExtra66 = 66;
export const CategoryNavExtra67 = 67;
export const CategoryNavExtra68 = 68;
export const CategoryNavExtra69 = 69;
export const CategoryNavExtra70 = 70;
export const CategoryNavExtra71 = 71;
export const CategoryNavExtra72 = 72;
export const CategoryNavExtra73 = 73;
export const CategoryNavExtra74 = 74;
export const CategoryNavExtra75 = 75;
export const CategoryNavExtra76 = 76;
export const CategoryNavExtra77 = 77;
export const CategoryNavExtra78 = 78;
export const CategoryNavExtra79 = 79;
export const CategoryNavExtra80 = 80;
export const CategoryNavExtra81 = 81;
export const CategoryNavExtra82 = 82;
export const CategoryNavExtra83 = 83;
export const CategoryNavExtra84 = 84;
export const CategoryNavExtra85 = 85;
export const CategoryNavExtra86 = 86;
export const CategoryNavExtra87 = 87;
export const CategoryNavExtra88 = 88;
export const CategoryNavExtra89 = 89;
export const CategoryNavExtra90 = 90;
export const CategoryNavExtra91 = 91;
export const CategoryNavExtra92 = 92;
export const CategoryNavExtra93 = 93;
export const CategoryNavExtra94 = 94;
export const CategoryNavExtra95 = 95;
export const CategoryNavExtra96 = 96;
export const CategoryNavExtra97 = 97;
export const CategoryNavExtra98 = 98;
export const CategoryNavExtra99 = 99;
export const CategoryNavExtra100 = 100;
export const CategoryNavExtra101 = 101;
export const CategoryNavExtra102 = 102;
export const CategoryNavExtra103 = 103;
export const CategoryNavExtra104 = 104;
export const CategoryNavExtra105 = 105;
export const CategoryNavExtra106 = 106;
export const CategoryNavExtra107 = 107;
export const CategoryNavExtra108 = 108;
export const CategoryNavExtra109 = 109;
export const CategoryNavExtra110 = 110;
export const CategoryNavExtra111 = 111;
export const CategoryNavExtra112 = 112;
export const CategoryNavExtra113 = 113;
export const CategoryNavExtra114 = 114;
export const CategoryNavExtra115 = 115;
export const CategoryNavExtra116 = 116;
export const CategoryNavExtra117 = 117;
export const CategoryNavExtra118 = 118;
export const CategoryNavExtra119 = 119;
export const CategoryNavExtra120 = 120;
export const CategoryNavExtra121 = 121;
export const CategoryNavExtra122 = 122;
export const CategoryNavExtra123 = 123;
export const CategoryNavExtra124 = 124;
export const CategoryNavExtra125 = 125;
export const CategoryNavExtra126 = 126;
export const CategoryNavExtra127 = 127;
export const CategoryNavExtra128 = 128;
export const CategoryNavExtra129 = 129;
export const CategoryNavExtra130 = 130;
export const CategoryNavExtra131 = 131;
export const CategoryNavExtra132 = 132;
export const CategoryNavExtra133 = 133;
export const CategoryNavExtra134 = 134;
export const CategoryNavExtra135 = 135;
export const CategoryNavExtra136 = 136;
export const CategoryNavExtra137 = 137;
export const CategoryNavExtra138 = 138;
export const CategoryNavExtra139 = 139;
export const CategoryNavExtra140 = 140;
export const CategoryNavExtra141 = 141;
export const CategoryNavExtra142 = 142;
export const CategoryNavExtra143 = 143;
export const CategoryNavExtra144 = 144;
export const CategoryNavExtra145 = 145;
export const CategoryNavExtra146 = 146;
export const CategoryNavExtra147 = 147;
export const CategoryNavExtra148 = 148;
export const CategoryNavExtra149 = 149;
export const CategoryNavExtra150 = 150;
export const CategoryNavExtra151 = 151;
export const CategoryNavExtra152 = 152;
export const CategoryNavExtra153 = 153;
export const CategoryNavExtra154 = 154;
export const CategoryNavExtra155 = 155;
export const CategoryNavExtra156 = 156;
export const CategoryNavExtra157 = 157;
export const CategoryNavExtra158 = 158;
export const CategoryNavExtra159 = 159;
export const CategoryNavExtra160 = 160;
export const CategoryNavExtra161 = 161;
export const CategoryNavExtra162 = 162;
export const CategoryNavExtra163 = 163;
export const CategoryNavExtra164 = 164;
export const CategoryNavExtra165 = 165;
export const CategoryNavExtra166 = 166;
export const CategoryNavExtra167 = 167;
export const CategoryNavExtra168 = 168;
export const CategoryNavExtra169 = 169;
export const CategoryNavExtra170 = 170;
export const CategoryNavExtra171 = 171;
export const CategoryNavExtra172 = 172;
export const CategoryNavExtra173 = 173;
export const CategoryNavExtra174 = 174;
export const CategoryNavExtra175 = 175;
export const CategoryNavExtra176 = 176;
export const CategoryNavExtra177 = 177;
export const CategoryNavExtra178 = 178;
export const CategoryNavExtra179 = 179;
export const CategoryNavExtra180 = 180;
export const CategoryNavExtra181 = 181;
export const CategoryNavExtra182 = 182;
export const CategoryNavExtra183 = 183;
export const CategoryNavExtra184 = 184;
export const CategoryNavExtra185 = 185;
export const CategoryNavExtra186 = 186;
export const CategoryNavExtra187 = 187;
export const CategoryNavExtra188 = 188;
export const CategoryNavExtra189 = 189;
export const CategoryNavExtra190 = 190;
export const CategoryNavExtra191 = 191;
export const CategoryNavExtra192 = 192;
export const CategoryNavExtra193 = 193;
export const CategoryNavExtra194 = 194;
export const CategoryNavExtra195 = 195;
export const CategoryNavExtra196 = 196;
export const CategoryNavExtra197 = 197;
export const CategoryNavExtra198 = 198;
export const CategoryNavExtra199 = 199;
export const CategoryNavExtra200 = 200;
export const CategoryNavExtra201 = 201;
export const CategoryNavExtra202 = 202;
export const CategoryNavExtra203 = 203;
export const CategoryNavExtra204 = 204;
export const CategoryNavExtra205 = 205;
export const CategoryNavExtra206 = 206;
export const CategoryNavExtra207 = 207;
export const CategoryNavExtra208 = 208;
export const CategoryNavExtra209 = 209;
export const CategoryNavExtra210 = 210;
export const CategoryNavExtra211 = 211;
export const CategoryNavExtra212 = 212;
export const CategoryNavExtra213 = 213;
export const CategoryNavExtra214 = 214;
export const CategoryNavExtra215 = 215;
export const CategoryNavExtra216 = 216;
export const CategoryNavExtra217 = 217;
export const CategoryNavExtra218 = 218;
export const CategoryNavExtra219 = 219;
export const CategoryNavExtra220 = 220;
export const CategoryNavExtra221 = 221;
export const CategoryNavExtra222 = 222;
export const CategoryNavExtra223 = 223;
export const CategoryNavExtra224 = 224;
export const CategoryNavExtra225 = 225;
export const CategoryNavExtra226 = 226;
export const CategoryNavExtra227 = 227;
export const CategoryNavExtra228 = 228;
export const CategoryNavExtra229 = 229;
export const CategoryNavExtra230 = 230;
export const CategoryNavExtra231 = 231;
export const CategoryNavExtra232 = 232;
export const CategoryNavExtra233 = 233;
export const CategoryNavExtra234 = 234;
export const CategoryNavExtra235 = 235;
export const CategoryNavExtra236 = 236;
export const CategoryNavExtra237 = 237;
export const CategoryNavExtra238 = 238;
export const CategoryNavExtra239 = 239;
export const CategoryNavExtra240 = 240;
export const CategoryNavExtra241 = 241;
export const CategoryNavExtra242 = 242;
export const CategoryNavExtra243 = 243;
export const CategoryNavExtra244 = 244;
export const CategoryNavExtra245 = 245;
export const CategoryNavExtra246 = 246;
export const CategoryNavExtra247 = 247;
export const CategoryNavExtra248 = 248;
export const CategoryNavExtra249 = 249;
export const CategoryNavExtra250 = 250;
export const CategoryNavExtra251 = 251;
export const CategoryNavExtra252 = 252;
export const CategoryNavExtra253 = 253;
export const CategoryNavExtra254 = 254;
export const CategoryNavExtra255 = 255;
export const CategoryNavExtra256 = 256;
export const CategoryNavExtra257 = 257;
export const CategoryNavExtra258 = 258;
export const CategoryNavExtra259 = 259;
export const CategoryNavExtra260 = 260;
export const CategoryNavExtra261 = 261;
export const CategoryNavExtra262 = 262;
export const CategoryNavExtra263 = 263;
export const CategoryNavExtra264 = 264;
export const CategoryNavExtra265 = 265;
export const CategoryNavExtra266 = 266;
export const CategoryNavExtra267 = 267;
export const CategoryNavExtra268 = 268;
export const CategoryNavExtra269 = 269;
export const CategoryNavExtra270 = 270;
export const CategoryNavExtra271 = 271;
export const CategoryNavExtra272 = 272;
export const CategoryNavExtra273 = 273;
export const CategoryNavExtra274 = 274;
export const CategoryNavExtra275 = 275;
export const CategoryNavExtra276 = 276;
export const CategoryNavExtra277 = 277;
export const CategoryNavExtra278 = 278;
export const CategoryNavExtra279 = 279;
export const CategoryNavExtra280 = 280;
export const CategoryNavExtra281 = 281;
export const CategoryNavExtra282 = 282;
export const CategoryNavExtra283 = 283;
export const CategoryNavExtra284 = 284;
export const CategoryNavExtra285 = 285;
export const CategoryNavExtra286 = 286;
export const CategoryNavExtra287 = 287;
export const CategoryNavExtra288 = 288;
export const CategoryNavExtra289 = 289;
export const CategoryNavExtra290 = 290;
export const CategoryNavExtra291 = 291;
export const CategoryNavExtra292 = 292;
export const CategoryNavExtra293 = 293;
export const CategoryNavExtra294 = 294;
export const CategoryNavExtra295 = 295;
export const CategoryNavExtra296 = 296;
export const CategoryNavExtra297 = 297;
export const CategoryNavExtra298 = 298;
export const CategoryNavExtra299 = 299;
export const CategoryNavExtra300 = 300;
export const CategoryNavExtra301 = 301;
export const CategoryNavExtra302 = 302;
export const CategoryNavExtra303 = 303;
export const CategoryNavExtra304 = 304;
export const CategoryNavExtra305 = 305;
export const CategoryNavExtra306 = 306;
export const CategoryNavExtra307 = 307;
export const CategoryNavExtra308 = 308;
export const CategoryNavExtra309 = 309;
export const CategoryNavExtra310 = 310;
export const CategoryNavExtra311 = 311;
export const CategoryNavExtra312 = 312;
export const CategoryNavExtra313 = 313;
export const CategoryNavExtra314 = 314;
export const CategoryNavExtra315 = 315;
export const CategoryNavExtra316 = 316;
export const CategoryNavExtra317 = 317;
export const CategoryNavExtra318 = 318;
export const CategoryNavExtra319 = 319;
export const CategoryNavExtra320 = 320;
export const CategoryNavExtra321 = 321;
export const CategoryNavExtra322 = 322;
export const CategoryNavExtra323 = 323;
export const CategoryNavExtra324 = 324;
export const CategoryNavExtra325 = 325;
export const CategoryNavExtra326 = 326;
export const CategoryNavExtra327 = 327;
export const CategoryNavExtra328 = 328;
export const CategoryNavExtra329 = 329;
export const CategoryNavExtra330 = 330;
export const CategoryNavExtra331 = 331;
export const CategoryNavExtra332 = 332;
export const CategoryNavExtra333 = 333;
export const CategoryNavExtra334 = 334;
export const CategoryNavExtra335 = 335;
export const CategoryNavExtra336 = 336;
export const CategoryNavExtra337 = 337;
export const CategoryNavExtra338 = 338;
export const CategoryNavExtra339 = 339;
export const CategoryNavExtra340 = 340;
export const CategoryNavExtra341 = 341;
export const CategoryNavExtra342 = 342;
export const CategoryNavExtra343 = 343;
export const CategoryNavExtra344 = 344;
export const CategoryNavExtra345 = 345;
export const CategoryNavExtra346 = 346;
export const CategoryNavExtra347 = 347;
export const CategoryNavExtra348 = 348;
export const CategoryNavExtra349 = 349;
export const CategoryNavExtra350 = 350;
export const CategoryNavExtra351 = 351;
export const CategoryNavExtra352 = 352;
export const CategoryNavExtra353 = 353;
export const CategoryNavExtra354 = 354;
export const CategoryNavExtra355 = 355;
export const CategoryNavExtra356 = 356;
export const CategoryNavExtra357 = 357;
export const CategoryNavExtra358 = 358;
export const CategoryNavExtra359 = 359;
export const CategoryNavExtra360 = 360;
export const CategoryNavExtra361 = 361;
export const CategoryNavExtra362 = 362;
export const CategoryNavExtra363 = 363;
export const CategoryNavExtra364 = 364;
export const CategoryNavExtra365 = 365;
export const CategoryNavExtra366 = 366;
export const CategoryNavExtra367 = 367;
export const CategoryNavExtra368 = 368;
export const CategoryNavExtra369 = 369;
export const CategoryNavExtra370 = 370;
export const CategoryNavExtra371 = 371;
export const CategoryNavExtra372 = 372;
export const CategoryNavExtra373 = 373;
export const CategoryNavExtra374 = 374;
export const CategoryNavExtra375 = 375;
export const CategoryNavExtra376 = 376;
export const CategoryNavExtra377 = 377;
export const CategoryNavExtra378 = 378;
export const CategoryNavExtra379 = 379;
export const CategoryNavExtra380 = 380;
export const CategoryNavExtra381 = 381;
export const CategoryNavExtra382 = 382;
export const CategoryNavExtra383 = 383;
export const CategoryNavExtra384 = 384;
export const CategoryNavExtra385 = 385;
export const CategoryNavExtra386 = 386;
export const CategoryNavExtra387 = 387;
export const CategoryNavExtra388 = 388;
export const CategoryNavExtra389 = 389;
export const CategoryNavExtra390 = 390;
export const CategoryNavExtra391 = 391;
export const CategoryNavExtra392 = 392;
export const CategoryNavExtra393 = 393;
export const CategoryNavExtra394 = 394;
export const CategoryNavExtra395 = 395;
export const CategoryNavExtra396 = 396;
export const CategoryNavExtra397 = 397;
export const CategoryNavExtra398 = 398;
export const CategoryNavExtra399 = 399;