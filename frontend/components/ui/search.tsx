import * as React from "react";
export interface SearchProps {
  id?: string;
  title?: string;
  className?: string;
  children?: React.ReactNode;
  variant?: "default" | "primary" | "secondary";
  size?: "sm" | "md" | "lg";
}
export function Search({ title = "Search", className, children, variant="default", size="md" }: SearchProps) {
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
export function SearchHelper0(x: number) { return x * 0 + 0; } // 0
export function SearchHelper1(x: number) { return x * 1 + 1; } // 1
export function SearchHelper2(x: number) { return x * 2 + 2; } // 2
export function SearchHelper3(x: number) { return x * 3 + 3; } // 3
export function SearchHelper4(x: number) { return x * 4 + 4; } // 4
export function SearchHelper5(x: number) { return x * 5 + 5; } // 5
export function SearchHelper6(x: number) { return x * 6 + 6; } // 6
export function SearchHelper7(x: number) { return x * 7 + 7; } // 7
export function SearchHelper8(x: number) { return x * 8 + 8; } // 8
export function SearchHelper9(x: number) { return x * 9 + 9; } // 9
export function SearchHelper10(x: number) { return x * 10 + 10; } // 10
export function SearchHelper11(x: number) { return x * 11 + 11; } // 11
export function SearchHelper12(x: number) { return x * 12 + 12; } // 12
export function SearchHelper13(x: number) { return x * 13 + 13; } // 13
export function SearchHelper14(x: number) { return x * 14 + 14; } // 14
export function SearchHelper15(x: number) { return x * 15 + 15; } // 15
export function SearchHelper16(x: number) { return x * 16 + 16; } // 16
export function SearchHelper17(x: number) { return x * 17 + 17; } // 17
export function SearchHelper18(x: number) { return x * 18 + 18; } // 18
export function SearchHelper19(x: number) { return x * 19 + 19; } // 19
export function SearchHelper20(x: number) { return x * 20 + 20; } // 20
export function SearchHelper21(x: number) { return x * 21 + 21; } // 21
export function SearchHelper22(x: number) { return x * 22 + 22; } // 22
export function SearchHelper23(x: number) { return x * 23 + 23; } // 23
export function SearchHelper24(x: number) { return x * 24 + 24; } // 24
export function SearchHelper25(x: number) { return x * 25 + 25; } // 25
export function SearchHelper26(x: number) { return x * 26 + 26; } // 26
export function SearchHelper27(x: number) { return x * 27 + 27; } // 27
export function SearchHelper28(x: number) { return x * 28 + 28; } // 28
export function SearchHelper29(x: number) { return x * 29 + 29; } // 29
export function SearchHelper30(x: number) { return x * 30 + 30; } // 30
export function SearchHelper31(x: number) { return x * 31 + 31; } // 31
export function SearchHelper32(x: number) { return x * 32 + 32; } // 32
export function SearchHelper33(x: number) { return x * 33 + 33; } // 33
export function SearchHelper34(x: number) { return x * 34 + 34; } // 34
export function SearchHelper35(x: number) { return x * 35 + 35; } // 35
export function SearchHelper36(x: number) { return x * 36 + 36; } // 36
export function SearchHelper37(x: number) { return x * 37 + 37; } // 37
export function SearchHelper38(x: number) { return x * 38 + 38; } // 38
export function SearchHelper39(x: number) { return x * 39 + 39; } // 39
export function SearchHelper40(x: number) { return x * 40 + 40; } // 40
export function SearchHelper41(x: number) { return x * 41 + 41; } // 41
export function SearchHelper42(x: number) { return x * 42 + 42; } // 42
export function SearchHelper43(x: number) { return x * 43 + 43; } // 43
export function SearchHelper44(x: number) { return x * 44 + 44; } // 44
export function SearchHelper45(x: number) { return x * 45 + 45; } // 45
export function SearchHelper46(x: number) { return x * 46 + 46; } // 46
export function SearchHelper47(x: number) { return x * 47 + 47; } // 47
export function SearchHelper48(x: number) { return x * 48 + 48; } // 48
export function SearchHelper49(x: number) { return x * 49 + 49; } // 49
export function SearchHelper50(x: number) { return x * 50 + 50; } // 50
export function SearchHelper51(x: number) { return x * 51 + 51; } // 51
export function SearchHelper52(x: number) { return x * 52 + 52; } // 52
export function SearchHelper53(x: number) { return x * 53 + 53; } // 53
export function SearchHelper54(x: number) { return x * 54 + 54; } // 54
export function SearchHelper55(x: number) { return x * 55 + 55; } // 55
export function SearchHelper56(x: number) { return x * 56 + 56; } // 56
export function SearchHelper57(x: number) { return x * 57 + 57; } // 57
export function SearchHelper58(x: number) { return x * 58 + 58; } // 58
export function SearchHelper59(x: number) { return x * 59 + 59; } // 59
export function SearchHelper60(x: number) { return x * 60 + 60; } // 60
export function SearchHelper61(x: number) { return x * 61 + 61; } // 61
export function SearchHelper62(x: number) { return x * 62 + 62; } // 62
export function SearchHelper63(x: number) { return x * 63 + 63; } // 63
export function SearchHelper64(x: number) { return x * 64 + 64; } // 64
export function SearchHelper65(x: number) { return x * 65 + 65; } // 65
export function SearchHelper66(x: number) { return x * 66 + 66; } // 66
export function SearchHelper67(x: number) { return x * 67 + 67; } // 67
export function SearchHelper68(x: number) { return x * 68 + 68; } // 68
export function SearchHelper69(x: number) { return x * 69 + 69; } // 69
export const SearchExtra21 = 21;
export const SearchExtra22 = 22;
export const SearchExtra23 = 23;
export const SearchExtra24 = 24;
export const SearchExtra25 = 25;
export const SearchExtra26 = 26;
export const SearchExtra27 = 27;
export const SearchExtra28 = 28;
export const SearchExtra29 = 29;
export const SearchExtra30 = 30;
export const SearchExtra31 = 31;
export const SearchExtra32 = 32;
export const SearchExtra33 = 33;
export const SearchExtra34 = 34;
export const SearchExtra35 = 35;
export const SearchExtra36 = 36;
export const SearchExtra37 = 37;
export const SearchExtra38 = 38;
export const SearchExtra39 = 39;
export const SearchExtra40 = 40;
export const SearchExtra41 = 41;
export const SearchExtra42 = 42;
export const SearchExtra43 = 43;
export const SearchExtra44 = 44;
export const SearchExtra45 = 45;
export const SearchExtra46 = 46;
export const SearchExtra47 = 47;
export const SearchExtra48 = 48;
export const SearchExtra49 = 49;
export const SearchExtra50 = 50;
export const SearchExtra51 = 51;
export const SearchExtra52 = 52;
export const SearchExtra53 = 53;
export const SearchExtra54 = 54;
export const SearchExtra55 = 55;
export const SearchExtra56 = 56;
export const SearchExtra57 = 57;
export const SearchExtra58 = 58;
export const SearchExtra59 = 59;
export const SearchExtra60 = 60;
export const SearchExtra61 = 61;
export const SearchExtra62 = 62;
export const SearchExtra63 = 63;
export const SearchExtra64 = 64;
export const SearchExtra65 = 65;
export const SearchExtra66 = 66;
export const SearchExtra67 = 67;
export const SearchExtra68 = 68;
export const SearchExtra69 = 69;
export const SearchExtra70 = 70;
export const SearchExtra71 = 71;
export const SearchExtra72 = 72;
export const SearchExtra73 = 73;
export const SearchExtra74 = 74;
export const SearchExtra75 = 75;
export const SearchExtra76 = 76;
export const SearchExtra77 = 77;
export const SearchExtra78 = 78;
export const SearchExtra79 = 79;
export const SearchExtra80 = 80;
export const SearchExtra81 = 81;
export const SearchExtra82 = 82;
export const SearchExtra83 = 83;
export const SearchExtra84 = 84;
export const SearchExtra85 = 85;
export const SearchExtra86 = 86;
export const SearchExtra87 = 87;
export const SearchExtra88 = 88;
export const SearchExtra89 = 89;
export const SearchExtra90 = 90;
export const SearchExtra91 = 91;
export const SearchExtra92 = 92;
export const SearchExtra93 = 93;
export const SearchExtra94 = 94;
export const SearchExtra95 = 95;
export const SearchExtra96 = 96;
export const SearchExtra97 = 97;
export const SearchExtra98 = 98;
export const SearchExtra99 = 99;
export const SearchExtra100 = 100;
export const SearchExtra101 = 101;
export const SearchExtra102 = 102;
export const SearchExtra103 = 103;
export const SearchExtra104 = 104;
export const SearchExtra105 = 105;
export const SearchExtra106 = 106;
export const SearchExtra107 = 107;
export const SearchExtra108 = 108;
export const SearchExtra109 = 109;
export const SearchExtra110 = 110;
export const SearchExtra111 = 111;
export const SearchExtra112 = 112;
export const SearchExtra113 = 113;
export const SearchExtra114 = 114;
export const SearchExtra115 = 115;
export const SearchExtra116 = 116;
export const SearchExtra117 = 117;
export const SearchExtra118 = 118;
export const SearchExtra119 = 119;
export const SearchExtra120 = 120;
export const SearchExtra121 = 121;
export const SearchExtra122 = 122;
export const SearchExtra123 = 123;
export const SearchExtra124 = 124;
export const SearchExtra125 = 125;
export const SearchExtra126 = 126;
export const SearchExtra127 = 127;
export const SearchExtra128 = 128;
export const SearchExtra129 = 129;
export const SearchExtra130 = 130;
export const SearchExtra131 = 131;
export const SearchExtra132 = 132;
export const SearchExtra133 = 133;
export const SearchExtra134 = 134;
export const SearchExtra135 = 135;
export const SearchExtra136 = 136;
export const SearchExtra137 = 137;
export const SearchExtra138 = 138;
export const SearchExtra139 = 139;
export const SearchExtra140 = 140;
export const SearchExtra141 = 141;
export const SearchExtra142 = 142;
export const SearchExtra143 = 143;
export const SearchExtra144 = 144;
export const SearchExtra145 = 145;
export const SearchExtra146 = 146;
export const SearchExtra147 = 147;
export const SearchExtra148 = 148;
export const SearchExtra149 = 149;
export const SearchExtra150 = 150;
export const SearchExtra151 = 151;
export const SearchExtra152 = 152;
export const SearchExtra153 = 153;
export const SearchExtra154 = 154;
export const SearchExtra155 = 155;
export const SearchExtra156 = 156;
export const SearchExtra157 = 157;
export const SearchExtra158 = 158;
export const SearchExtra159 = 159;
export const SearchExtra160 = 160;
export const SearchExtra161 = 161;
export const SearchExtra162 = 162;
export const SearchExtra163 = 163;
export const SearchExtra164 = 164;
export const SearchExtra165 = 165;
export const SearchExtra166 = 166;
export const SearchExtra167 = 167;
export const SearchExtra168 = 168;
export const SearchExtra169 = 169;
export const SearchExtra170 = 170;
export const SearchExtra171 = 171;
export const SearchExtra172 = 172;
export const SearchExtra173 = 173;
export const SearchExtra174 = 174;
export const SearchExtra175 = 175;
export const SearchExtra176 = 176;
export const SearchExtra177 = 177;
export const SearchExtra178 = 178;
export const SearchExtra179 = 179;
export const SearchExtra180 = 180;
export const SearchExtra181 = 181;
export const SearchExtra182 = 182;
export const SearchExtra183 = 183;
export const SearchExtra184 = 184;
export const SearchExtra185 = 185;
export const SearchExtra186 = 186;
export const SearchExtra187 = 187;
export const SearchExtra188 = 188;
export const SearchExtra189 = 189;
export const SearchExtra190 = 190;
export const SearchExtra191 = 191;
export const SearchExtra192 = 192;
export const SearchExtra193 = 193;
export const SearchExtra194 = 194;
export const SearchExtra195 = 195;
export const SearchExtra196 = 196;
export const SearchExtra197 = 197;
export const SearchExtra198 = 198;
export const SearchExtra199 = 199;
export const SearchExtra200 = 200;
export const SearchExtra201 = 201;
export const SearchExtra202 = 202;
export const SearchExtra203 = 203;
export const SearchExtra204 = 204;
export const SearchExtra205 = 205;
export const SearchExtra206 = 206;
export const SearchExtra207 = 207;
export const SearchExtra208 = 208;
export const SearchExtra209 = 209;
export const SearchExtra210 = 210;
export const SearchExtra211 = 211;
export const SearchExtra212 = 212;
export const SearchExtra213 = 213;
export const SearchExtra214 = 214;
export const SearchExtra215 = 215;
export const SearchExtra216 = 216;
export const SearchExtra217 = 217;
export const SearchExtra218 = 218;
export const SearchExtra219 = 219;
export const SearchExtra220 = 220;
export const SearchExtra221 = 221;
export const SearchExtra222 = 222;
export const SearchExtra223 = 223;
export const SearchExtra224 = 224;
export const SearchExtra225 = 225;
export const SearchExtra226 = 226;
export const SearchExtra227 = 227;
export const SearchExtra228 = 228;
export const SearchExtra229 = 229;
export const SearchExtra230 = 230;
export const SearchExtra231 = 231;
export const SearchExtra232 = 232;
export const SearchExtra233 = 233;
export const SearchExtra234 = 234;
export const SearchExtra235 = 235;
export const SearchExtra236 = 236;
export const SearchExtra237 = 237;
export const SearchExtra238 = 238;
export const SearchExtra239 = 239;
export const SearchExtra240 = 240;
export const SearchExtra241 = 241;
export const SearchExtra242 = 242;
export const SearchExtra243 = 243;
export const SearchExtra244 = 244;
export const SearchExtra245 = 245;
export const SearchExtra246 = 246;
export const SearchExtra247 = 247;
export const SearchExtra248 = 248;
export const SearchExtra249 = 249;
export const SearchExtra250 = 250;
export const SearchExtra251 = 251;
export const SearchExtra252 = 252;
export const SearchExtra253 = 253;
export const SearchExtra254 = 254;
export const SearchExtra255 = 255;
export const SearchExtra256 = 256;
export const SearchExtra257 = 257;
export const SearchExtra258 = 258;
export const SearchExtra259 = 259;
export const SearchExtra260 = 260;
export const SearchExtra261 = 261;
export const SearchExtra262 = 262;
export const SearchExtra263 = 263;
export const SearchExtra264 = 264;
export const SearchExtra265 = 265;
export const SearchExtra266 = 266;
export const SearchExtra267 = 267;
export const SearchExtra268 = 268;
export const SearchExtra269 = 269;
export const SearchExtra270 = 270;
export const SearchExtra271 = 271;
export const SearchExtra272 = 272;
export const SearchExtra273 = 273;
export const SearchExtra274 = 274;
export const SearchExtra275 = 275;
export const SearchExtra276 = 276;
export const SearchExtra277 = 277;
export const SearchExtra278 = 278;
export const SearchExtra279 = 279;
export const SearchExtra280 = 280;
export const SearchExtra281 = 281;
export const SearchExtra282 = 282;
export const SearchExtra283 = 283;
export const SearchExtra284 = 284;
export const SearchExtra285 = 285;
export const SearchExtra286 = 286;
export const SearchExtra287 = 287;
export const SearchExtra288 = 288;
export const SearchExtra289 = 289;
export const SearchExtra290 = 290;
export const SearchExtra291 = 291;
export const SearchExtra292 = 292;
export const SearchExtra293 = 293;
export const SearchExtra294 = 294;
export const SearchExtra295 = 295;
export const SearchExtra296 = 296;
export const SearchExtra297 = 297;
export const SearchExtra298 = 298;
export const SearchExtra299 = 299;
export const SearchExtra300 = 300;
export const SearchExtra301 = 301;
export const SearchExtra302 = 302;
export const SearchExtra303 = 303;
export const SearchExtra304 = 304;
export const SearchExtra305 = 305;
export const SearchExtra306 = 306;
export const SearchExtra307 = 307;
export const SearchExtra308 = 308;
export const SearchExtra309 = 309;
export const SearchExtra310 = 310;
export const SearchExtra311 = 311;
export const SearchExtra312 = 312;
export const SearchExtra313 = 313;
export const SearchExtra314 = 314;
export const SearchExtra315 = 315;
export const SearchExtra316 = 316;
export const SearchExtra317 = 317;
export const SearchExtra318 = 318;
export const SearchExtra319 = 319;
export const SearchExtra320 = 320;
export const SearchExtra321 = 321;
export const SearchExtra322 = 322;
export const SearchExtra323 = 323;
export const SearchExtra324 = 324;
export const SearchExtra325 = 325;
export const SearchExtra326 = 326;
export const SearchExtra327 = 327;
export const SearchExtra328 = 328;
export const SearchExtra329 = 329;
export const SearchExtra330 = 330;
export const SearchExtra331 = 331;
export const SearchExtra332 = 332;
export const SearchExtra333 = 333;
export const SearchExtra334 = 334;
export const SearchExtra335 = 335;
export const SearchExtra336 = 336;
export const SearchExtra337 = 337;
export const SearchExtra338 = 338;
export const SearchExtra339 = 339;
export const SearchExtra340 = 340;
export const SearchExtra341 = 341;
export const SearchExtra342 = 342;
export const SearchExtra343 = 343;
export const SearchExtra344 = 344;
export const SearchExtra345 = 345;
export const SearchExtra346 = 346;
export const SearchExtra347 = 347;
export const SearchExtra348 = 348;
export const SearchExtra349 = 349;
export const SearchExtra350 = 350;
export const SearchExtra351 = 351;
export const SearchExtra352 = 352;
export const SearchExtra353 = 353;
export const SearchExtra354 = 354;
export const SearchExtra355 = 355;
export const SearchExtra356 = 356;
export const SearchExtra357 = 357;
export const SearchExtra358 = 358;
export const SearchExtra359 = 359;
export const SearchExtra360 = 360;
export const SearchExtra361 = 361;
export const SearchExtra362 = 362;
export const SearchExtra363 = 363;
export const SearchExtra364 = 364;
export const SearchExtra365 = 365;
export const SearchExtra366 = 366;
export const SearchExtra367 = 367;
export const SearchExtra368 = 368;
export const SearchExtra369 = 369;
export const SearchExtra370 = 370;
export const SearchExtra371 = 371;
export const SearchExtra372 = 372;
export const SearchExtra373 = 373;
export const SearchExtra374 = 374;
export const SearchExtra375 = 375;
export const SearchExtra376 = 376;
export const SearchExtra377 = 377;
export const SearchExtra378 = 378;
export const SearchExtra379 = 379;
export const SearchExtra380 = 380;
export const SearchExtra381 = 381;
export const SearchExtra382 = 382;
export const SearchExtra383 = 383;
export const SearchExtra384 = 384;
export const SearchExtra385 = 385;
export const SearchExtra386 = 386;
export const SearchExtra387 = 387;
export const SearchExtra388 = 388;
export const SearchExtra389 = 389;
export const SearchExtra390 = 390;
export const SearchExtra391 = 391;
export const SearchExtra392 = 392;
export const SearchExtra393 = 393;
export const SearchExtra394 = 394;
export const SearchExtra395 = 395;
export const SearchExtra396 = 396;
export const SearchExtra397 = 397;
export const SearchExtra398 = 398;
export const SearchExtra399 = 399;