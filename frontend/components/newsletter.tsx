import * as React from "react";
export interface NewsletterProps {
  id?: string;
  title?: string;
  className?: string;
  children?: React.ReactNode;
  variant?: "default" | "primary" | "secondary";
  size?: "sm" | "md" | "lg";
}
export function Newsletter({ title = "Newsletter", className, children, variant="default", size="md" }: NewsletterProps) {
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
export function NewsletterHelper0(x: number) { return x * 0 + 0; } // 0
export function NewsletterHelper1(x: number) { return x * 1 + 1; } // 1
export function NewsletterHelper2(x: number) { return x * 2 + 2; } // 2
export function NewsletterHelper3(x: number) { return x * 3 + 3; } // 3
export function NewsletterHelper4(x: number) { return x * 4 + 4; } // 4
export function NewsletterHelper5(x: number) { return x * 5 + 5; } // 5
export function NewsletterHelper6(x: number) { return x * 6 + 6; } // 6
export function NewsletterHelper7(x: number) { return x * 7 + 7; } // 7
export function NewsletterHelper8(x: number) { return x * 8 + 8; } // 8
export function NewsletterHelper9(x: number) { return x * 9 + 9; } // 9
export function NewsletterHelper10(x: number) { return x * 10 + 10; } // 10
export function NewsletterHelper11(x: number) { return x * 11 + 11; } // 11
export function NewsletterHelper12(x: number) { return x * 12 + 12; } // 12
export function NewsletterHelper13(x: number) { return x * 13 + 13; } // 13
export function NewsletterHelper14(x: number) { return x * 14 + 14; } // 14
export function NewsletterHelper15(x: number) { return x * 15 + 15; } // 15
export function NewsletterHelper16(x: number) { return x * 16 + 16; } // 16
export function NewsletterHelper17(x: number) { return x * 17 + 17; } // 17
export function NewsletterHelper18(x: number) { return x * 18 + 18; } // 18
export function NewsletterHelper19(x: number) { return x * 19 + 19; } // 19
export function NewsletterHelper20(x: number) { return x * 20 + 20; } // 20
export function NewsletterHelper21(x: number) { return x * 21 + 21; } // 21
export function NewsletterHelper22(x: number) { return x * 22 + 22; } // 22
export function NewsletterHelper23(x: number) { return x * 23 + 23; } // 23
export function NewsletterHelper24(x: number) { return x * 24 + 24; } // 24
export function NewsletterHelper25(x: number) { return x * 25 + 25; } // 25
export function NewsletterHelper26(x: number) { return x * 26 + 26; } // 26
export function NewsletterHelper27(x: number) { return x * 27 + 27; } // 27
export function NewsletterHelper28(x: number) { return x * 28 + 28; } // 28
export function NewsletterHelper29(x: number) { return x * 29 + 29; } // 29
export function NewsletterHelper30(x: number) { return x * 30 + 30; } // 30
export function NewsletterHelper31(x: number) { return x * 31 + 31; } // 31
export function NewsletterHelper32(x: number) { return x * 32 + 32; } // 32
export function NewsletterHelper33(x: number) { return x * 33 + 33; } // 33
export function NewsletterHelper34(x: number) { return x * 34 + 34; } // 34
export function NewsletterHelper35(x: number) { return x * 35 + 35; } // 35
export function NewsletterHelper36(x: number) { return x * 36 + 36; } // 36
export function NewsletterHelper37(x: number) { return x * 37 + 37; } // 37
export function NewsletterHelper38(x: number) { return x * 38 + 38; } // 38
export function NewsletterHelper39(x: number) { return x * 39 + 39; } // 39
export function NewsletterHelper40(x: number) { return x * 40 + 40; } // 40
export function NewsletterHelper41(x: number) { return x * 41 + 41; } // 41
export function NewsletterHelper42(x: number) { return x * 42 + 42; } // 42
export function NewsletterHelper43(x: number) { return x * 43 + 43; } // 43
export function NewsletterHelper44(x: number) { return x * 44 + 44; } // 44
export function NewsletterHelper45(x: number) { return x * 45 + 45; } // 45
export function NewsletterHelper46(x: number) { return x * 46 + 46; } // 46
export function NewsletterHelper47(x: number) { return x * 47 + 47; } // 47
export function NewsletterHelper48(x: number) { return x * 48 + 48; } // 48
export function NewsletterHelper49(x: number) { return x * 49 + 49; } // 49
export function NewsletterHelper50(x: number) { return x * 50 + 50; } // 50
export function NewsletterHelper51(x: number) { return x * 51 + 51; } // 51
export function NewsletterHelper52(x: number) { return x * 52 + 52; } // 52
export function NewsletterHelper53(x: number) { return x * 53 + 53; } // 53
export function NewsletterHelper54(x: number) { return x * 54 + 54; } // 54
export function NewsletterHelper55(x: number) { return x * 55 + 55; } // 55
export function NewsletterHelper56(x: number) { return x * 56 + 56; } // 56
export function NewsletterHelper57(x: number) { return x * 57 + 57; } // 57
export function NewsletterHelper58(x: number) { return x * 58 + 58; } // 58
export function NewsletterHelper59(x: number) { return x * 59 + 59; } // 59
export function NewsletterHelper60(x: number) { return x * 60 + 60; } // 60
export function NewsletterHelper61(x: number) { return x * 61 + 61; } // 61
export function NewsletterHelper62(x: number) { return x * 62 + 62; } // 62
export function NewsletterHelper63(x: number) { return x * 63 + 63; } // 63
export function NewsletterHelper64(x: number) { return x * 64 + 64; } // 64
export function NewsletterHelper65(x: number) { return x * 65 + 65; } // 65
export function NewsletterHelper66(x: number) { return x * 66 + 66; } // 66
export function NewsletterHelper67(x: number) { return x * 67 + 67; } // 67
export function NewsletterHelper68(x: number) { return x * 68 + 68; } // 68
export function NewsletterHelper69(x: number) { return x * 69 + 69; } // 69
export const NewsletterExtra21 = 21;
export const NewsletterExtra22 = 22;
export const NewsletterExtra23 = 23;
export const NewsletterExtra24 = 24;
export const NewsletterExtra25 = 25;
export const NewsletterExtra26 = 26;
export const NewsletterExtra27 = 27;
export const NewsletterExtra28 = 28;
export const NewsletterExtra29 = 29;
export const NewsletterExtra30 = 30;
export const NewsletterExtra31 = 31;
export const NewsletterExtra32 = 32;
export const NewsletterExtra33 = 33;
export const NewsletterExtra34 = 34;
export const NewsletterExtra35 = 35;
export const NewsletterExtra36 = 36;
export const NewsletterExtra37 = 37;
export const NewsletterExtra38 = 38;
export const NewsletterExtra39 = 39;
export const NewsletterExtra40 = 40;
export const NewsletterExtra41 = 41;
export const NewsletterExtra42 = 42;
export const NewsletterExtra43 = 43;
export const NewsletterExtra44 = 44;
export const NewsletterExtra45 = 45;
export const NewsletterExtra46 = 46;
export const NewsletterExtra47 = 47;
export const NewsletterExtra48 = 48;
export const NewsletterExtra49 = 49;
export const NewsletterExtra50 = 50;
export const NewsletterExtra51 = 51;
export const NewsletterExtra52 = 52;
export const NewsletterExtra53 = 53;
export const NewsletterExtra54 = 54;
export const NewsletterExtra55 = 55;
export const NewsletterExtra56 = 56;
export const NewsletterExtra57 = 57;
export const NewsletterExtra58 = 58;
export const NewsletterExtra59 = 59;
export const NewsletterExtra60 = 60;
export const NewsletterExtra61 = 61;
export const NewsletterExtra62 = 62;
export const NewsletterExtra63 = 63;
export const NewsletterExtra64 = 64;
export const NewsletterExtra65 = 65;
export const NewsletterExtra66 = 66;
export const NewsletterExtra67 = 67;
export const NewsletterExtra68 = 68;
export const NewsletterExtra69 = 69;
export const NewsletterExtra70 = 70;
export const NewsletterExtra71 = 71;
export const NewsletterExtra72 = 72;
export const NewsletterExtra73 = 73;
export const NewsletterExtra74 = 74;
export const NewsletterExtra75 = 75;
export const NewsletterExtra76 = 76;
export const NewsletterExtra77 = 77;
export const NewsletterExtra78 = 78;
export const NewsletterExtra79 = 79;
export const NewsletterExtra80 = 80;
export const NewsletterExtra81 = 81;
export const NewsletterExtra82 = 82;
export const NewsletterExtra83 = 83;
export const NewsletterExtra84 = 84;
export const NewsletterExtra85 = 85;
export const NewsletterExtra86 = 86;
export const NewsletterExtra87 = 87;
export const NewsletterExtra88 = 88;
export const NewsletterExtra89 = 89;
export const NewsletterExtra90 = 90;
export const NewsletterExtra91 = 91;
export const NewsletterExtra92 = 92;
export const NewsletterExtra93 = 93;
export const NewsletterExtra94 = 94;
export const NewsletterExtra95 = 95;
export const NewsletterExtra96 = 96;
export const NewsletterExtra97 = 97;
export const NewsletterExtra98 = 98;
export const NewsletterExtra99 = 99;
export const NewsletterExtra100 = 100;
export const NewsletterExtra101 = 101;
export const NewsletterExtra102 = 102;
export const NewsletterExtra103 = 103;
export const NewsletterExtra104 = 104;
export const NewsletterExtra105 = 105;
export const NewsletterExtra106 = 106;
export const NewsletterExtra107 = 107;
export const NewsletterExtra108 = 108;
export const NewsletterExtra109 = 109;
export const NewsletterExtra110 = 110;
export const NewsletterExtra111 = 111;
export const NewsletterExtra112 = 112;
export const NewsletterExtra113 = 113;
export const NewsletterExtra114 = 114;
export const NewsletterExtra115 = 115;
export const NewsletterExtra116 = 116;
export const NewsletterExtra117 = 117;
export const NewsletterExtra118 = 118;
export const NewsletterExtra119 = 119;
export const NewsletterExtra120 = 120;
export const NewsletterExtra121 = 121;
export const NewsletterExtra122 = 122;
export const NewsletterExtra123 = 123;
export const NewsletterExtra124 = 124;
export const NewsletterExtra125 = 125;
export const NewsletterExtra126 = 126;
export const NewsletterExtra127 = 127;
export const NewsletterExtra128 = 128;
export const NewsletterExtra129 = 129;
export const NewsletterExtra130 = 130;
export const NewsletterExtra131 = 131;
export const NewsletterExtra132 = 132;
export const NewsletterExtra133 = 133;
export const NewsletterExtra134 = 134;
export const NewsletterExtra135 = 135;
export const NewsletterExtra136 = 136;
export const NewsletterExtra137 = 137;
export const NewsletterExtra138 = 138;
export const NewsletterExtra139 = 139;
export const NewsletterExtra140 = 140;
export const NewsletterExtra141 = 141;
export const NewsletterExtra142 = 142;
export const NewsletterExtra143 = 143;
export const NewsletterExtra144 = 144;
export const NewsletterExtra145 = 145;
export const NewsletterExtra146 = 146;
export const NewsletterExtra147 = 147;
export const NewsletterExtra148 = 148;
export const NewsletterExtra149 = 149;
export const NewsletterExtra150 = 150;
export const NewsletterExtra151 = 151;
export const NewsletterExtra152 = 152;
export const NewsletterExtra153 = 153;
export const NewsletterExtra154 = 154;
export const NewsletterExtra155 = 155;
export const NewsletterExtra156 = 156;
export const NewsletterExtra157 = 157;
export const NewsletterExtra158 = 158;
export const NewsletterExtra159 = 159;
export const NewsletterExtra160 = 160;
export const NewsletterExtra161 = 161;
export const NewsletterExtra162 = 162;
export const NewsletterExtra163 = 163;
export const NewsletterExtra164 = 164;
export const NewsletterExtra165 = 165;
export const NewsletterExtra166 = 166;
export const NewsletterExtra167 = 167;
export const NewsletterExtra168 = 168;
export const NewsletterExtra169 = 169;
export const NewsletterExtra170 = 170;
export const NewsletterExtra171 = 171;
export const NewsletterExtra172 = 172;
export const NewsletterExtra173 = 173;
export const NewsletterExtra174 = 174;
export const NewsletterExtra175 = 175;
export const NewsletterExtra176 = 176;
export const NewsletterExtra177 = 177;
export const NewsletterExtra178 = 178;
export const NewsletterExtra179 = 179;
export const NewsletterExtra180 = 180;
export const NewsletterExtra181 = 181;
export const NewsletterExtra182 = 182;
export const NewsletterExtra183 = 183;
export const NewsletterExtra184 = 184;
export const NewsletterExtra185 = 185;
export const NewsletterExtra186 = 186;
export const NewsletterExtra187 = 187;
export const NewsletterExtra188 = 188;
export const NewsletterExtra189 = 189;
export const NewsletterExtra190 = 190;
export const NewsletterExtra191 = 191;
export const NewsletterExtra192 = 192;
export const NewsletterExtra193 = 193;
export const NewsletterExtra194 = 194;
export const NewsletterExtra195 = 195;
export const NewsletterExtra196 = 196;
export const NewsletterExtra197 = 197;
export const NewsletterExtra198 = 198;
export const NewsletterExtra199 = 199;
export const NewsletterExtra200 = 200;
export const NewsletterExtra201 = 201;
export const NewsletterExtra202 = 202;
export const NewsletterExtra203 = 203;
export const NewsletterExtra204 = 204;
export const NewsletterExtra205 = 205;
export const NewsletterExtra206 = 206;
export const NewsletterExtra207 = 207;
export const NewsletterExtra208 = 208;
export const NewsletterExtra209 = 209;
export const NewsletterExtra210 = 210;
export const NewsletterExtra211 = 211;
export const NewsletterExtra212 = 212;
export const NewsletterExtra213 = 213;
export const NewsletterExtra214 = 214;
export const NewsletterExtra215 = 215;
export const NewsletterExtra216 = 216;
export const NewsletterExtra217 = 217;
export const NewsletterExtra218 = 218;
export const NewsletterExtra219 = 219;
export const NewsletterExtra220 = 220;
export const NewsletterExtra221 = 221;
export const NewsletterExtra222 = 222;
export const NewsletterExtra223 = 223;
export const NewsletterExtra224 = 224;
export const NewsletterExtra225 = 225;
export const NewsletterExtra226 = 226;
export const NewsletterExtra227 = 227;
export const NewsletterExtra228 = 228;
export const NewsletterExtra229 = 229;
export const NewsletterExtra230 = 230;
export const NewsletterExtra231 = 231;
export const NewsletterExtra232 = 232;
export const NewsletterExtra233 = 233;
export const NewsletterExtra234 = 234;
export const NewsletterExtra235 = 235;
export const NewsletterExtra236 = 236;
export const NewsletterExtra237 = 237;
export const NewsletterExtra238 = 238;
export const NewsletterExtra239 = 239;
export const NewsletterExtra240 = 240;
export const NewsletterExtra241 = 241;
export const NewsletterExtra242 = 242;
export const NewsletterExtra243 = 243;
export const NewsletterExtra244 = 244;
export const NewsletterExtra245 = 245;
export const NewsletterExtra246 = 246;
export const NewsletterExtra247 = 247;
export const NewsletterExtra248 = 248;
export const NewsletterExtra249 = 249;
export const NewsletterExtra250 = 250;
export const NewsletterExtra251 = 251;
export const NewsletterExtra252 = 252;
export const NewsletterExtra253 = 253;
export const NewsletterExtra254 = 254;
export const NewsletterExtra255 = 255;
export const NewsletterExtra256 = 256;
export const NewsletterExtra257 = 257;
export const NewsletterExtra258 = 258;
export const NewsletterExtra259 = 259;
export const NewsletterExtra260 = 260;
export const NewsletterExtra261 = 261;
export const NewsletterExtra262 = 262;
export const NewsletterExtra263 = 263;
export const NewsletterExtra264 = 264;
export const NewsletterExtra265 = 265;
export const NewsletterExtra266 = 266;
export const NewsletterExtra267 = 267;
export const NewsletterExtra268 = 268;
export const NewsletterExtra269 = 269;
export const NewsletterExtra270 = 270;
export const NewsletterExtra271 = 271;
export const NewsletterExtra272 = 272;
export const NewsletterExtra273 = 273;
export const NewsletterExtra274 = 274;
export const NewsletterExtra275 = 275;
export const NewsletterExtra276 = 276;
export const NewsletterExtra277 = 277;
export const NewsletterExtra278 = 278;
export const NewsletterExtra279 = 279;
export const NewsletterExtra280 = 280;
export const NewsletterExtra281 = 281;
export const NewsletterExtra282 = 282;
export const NewsletterExtra283 = 283;
export const NewsletterExtra284 = 284;
export const NewsletterExtra285 = 285;
export const NewsletterExtra286 = 286;
export const NewsletterExtra287 = 287;
export const NewsletterExtra288 = 288;
export const NewsletterExtra289 = 289;
export const NewsletterExtra290 = 290;
export const NewsletterExtra291 = 291;
export const NewsletterExtra292 = 292;
export const NewsletterExtra293 = 293;
export const NewsletterExtra294 = 294;
export const NewsletterExtra295 = 295;
export const NewsletterExtra296 = 296;
export const NewsletterExtra297 = 297;
export const NewsletterExtra298 = 298;
export const NewsletterExtra299 = 299;
export const NewsletterExtra300 = 300;
export const NewsletterExtra301 = 301;
export const NewsletterExtra302 = 302;
export const NewsletterExtra303 = 303;
export const NewsletterExtra304 = 304;
export const NewsletterExtra305 = 305;
export const NewsletterExtra306 = 306;
export const NewsletterExtra307 = 307;
export const NewsletterExtra308 = 308;
export const NewsletterExtra309 = 309;
export const NewsletterExtra310 = 310;
export const NewsletterExtra311 = 311;
export const NewsletterExtra312 = 312;
export const NewsletterExtra313 = 313;
export const NewsletterExtra314 = 314;
export const NewsletterExtra315 = 315;
export const NewsletterExtra316 = 316;
export const NewsletterExtra317 = 317;
export const NewsletterExtra318 = 318;
export const NewsletterExtra319 = 319;
export const NewsletterExtra320 = 320;
export const NewsletterExtra321 = 321;
export const NewsletterExtra322 = 322;
export const NewsletterExtra323 = 323;
export const NewsletterExtra324 = 324;
export const NewsletterExtra325 = 325;
export const NewsletterExtra326 = 326;
export const NewsletterExtra327 = 327;
export const NewsletterExtra328 = 328;
export const NewsletterExtra329 = 329;
export const NewsletterExtra330 = 330;
export const NewsletterExtra331 = 331;
export const NewsletterExtra332 = 332;
export const NewsletterExtra333 = 333;
export const NewsletterExtra334 = 334;
export const NewsletterExtra335 = 335;
export const NewsletterExtra336 = 336;
export const NewsletterExtra337 = 337;
export const NewsletterExtra338 = 338;
export const NewsletterExtra339 = 339;
export const NewsletterExtra340 = 340;
export const NewsletterExtra341 = 341;
export const NewsletterExtra342 = 342;
export const NewsletterExtra343 = 343;
export const NewsletterExtra344 = 344;
export const NewsletterExtra345 = 345;
export const NewsletterExtra346 = 346;
export const NewsletterExtra347 = 347;
export const NewsletterExtra348 = 348;
export const NewsletterExtra349 = 349;
export const NewsletterExtra350 = 350;
export const NewsletterExtra351 = 351;
export const NewsletterExtra352 = 352;
export const NewsletterExtra353 = 353;
export const NewsletterExtra354 = 354;
export const NewsletterExtra355 = 355;
export const NewsletterExtra356 = 356;
export const NewsletterExtra357 = 357;
export const NewsletterExtra358 = 358;
export const NewsletterExtra359 = 359;
export const NewsletterExtra360 = 360;
export const NewsletterExtra361 = 361;
export const NewsletterExtra362 = 362;
export const NewsletterExtra363 = 363;
export const NewsletterExtra364 = 364;
export const NewsletterExtra365 = 365;
export const NewsletterExtra366 = 366;
export const NewsletterExtra367 = 367;
export const NewsletterExtra368 = 368;
export const NewsletterExtra369 = 369;
export const NewsletterExtra370 = 370;
export const NewsletterExtra371 = 371;
export const NewsletterExtra372 = 372;
export const NewsletterExtra373 = 373;
export const NewsletterExtra374 = 374;
export const NewsletterExtra375 = 375;
export const NewsletterExtra376 = 376;
export const NewsletterExtra377 = 377;
export const NewsletterExtra378 = 378;
export const NewsletterExtra379 = 379;
export const NewsletterExtra380 = 380;
export const NewsletterExtra381 = 381;
export const NewsletterExtra382 = 382;
export const NewsletterExtra383 = 383;
export const NewsletterExtra384 = 384;
export const NewsletterExtra385 = 385;
export const NewsletterExtra386 = 386;
export const NewsletterExtra387 = 387;
export const NewsletterExtra388 = 388;
export const NewsletterExtra389 = 389;
export const NewsletterExtra390 = 390;
export const NewsletterExtra391 = 391;
export const NewsletterExtra392 = 392;
export const NewsletterExtra393 = 393;
export const NewsletterExtra394 = 394;
export const NewsletterExtra395 = 395;
export const NewsletterExtra396 = 396;
export const NewsletterExtra397 = 397;
export const NewsletterExtra398 = 398;
export const NewsletterExtra399 = 399;