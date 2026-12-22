# This script was made by Takahiro Hirao, June 2021.
#
# circle -> no report trial; squre -> report trial
#

scenario = "task_0212_block1_CB2";

/*for experiment, activate line 9 and 10 (comment out line 13 and 14)*/
#scenario_type=fMRI;
#pulses_per_scan=1;

/*for emulation, activate line 13 and 14 (comment out line 9 and 10)*/
scenario_type=fMRI_emulation;
scan_period=1000;

pulse_code = 255;

response_matching = simple_matching;
active_buttons = 2;
button_codes = 1,2;
pulse_width = 50;
default_text_color = 255,255,255; 
default_font = "Arial"; 
default_background_color = 128, 128, 128;

begin;
/*monitor resolution*/
$width = 1920;
$height = 1080;

$sq_cen_len = 150; #side length of the center square
$sq_per_len = 300; #side length of the peripheral square
$target_coord = 180;

array{
	ellipse_graphic{ellipse_height = 170; ellipse_width = 170; color = 253, 0, 0;}; # ff0000
	ellipse_graphic{ellipse_height = 170; ellipse_width = 170; color = 254, 147, 0;}; # ffaa00
	ellipse_graphic{ellipse_height = 170; ellipse_width = 170; color = 167, 229, 0;}; # aaff00
	ellipse_graphic{ellipse_height = 170; ellipse_width = 170; color = 0, 229, 0;}; # 00ff00
	ellipse_graphic{ellipse_height = 170; ellipse_width = 170; color = 0, 229, 138;}; # 00ffa9
	ellipse_graphic{ellipse_height = 170; ellipse_width = 170; color = 0, 147, 215;}; # 00a9ff
	ellipse_graphic{ellipse_height = 170; ellipse_width = 170; color = 0, 0, 215;}; # 0000ff
	ellipse_graphic{ellipse_height = 170; ellipse_width = 170; color = 167, 0, 215;}; # aa00ff
	ellipse_graphic{ellipse_height = 170; ellipse_width = 170; color = 253, 0, 138;}; # ff00aa
}ary_Color;

array{
	ellipse_graphic{ellipse_height = 170; ellipse_width = 170; color = 253, 0, 0;}; # ff0000
	ellipse_graphic{ellipse_height = 170; ellipse_width = 170; color = 254, 147, 0;}; # ffaa00
	ellipse_graphic{ellipse_height = 170; ellipse_width = 170; color = 167, 229, 0;}; # aaff00
	ellipse_graphic{ellipse_height = 170; ellipse_width = 170; color = 0, 229, 0;}; # 00ff00
	ellipse_graphic{ellipse_height = 170; ellipse_width = 170; color = 0, 229, 138;}; # 00ffa9
	ellipse_graphic{ellipse_height = 170; ellipse_width = 170; color = 0, 147, 215;}; # 00a9ff
	ellipse_graphic{ellipse_height = 170; ellipse_width = 170; color = 0, 0, 215;}; # 0000ff
	ellipse_graphic{ellipse_height = 170; ellipse_width = 170; color = 167, 0, 215;}; # aa00ff
	ellipse_graphic{ellipse_height = 170; ellipse_width = 170; color = 253, 0, 138;}; # ff00aa
}ary_eval_Color;

line_graphic {
   coordinates = 0, 0, '$sq_per_len + ($target_coord - $sq_per_len /2)', '$sq_per_len + ($target_coord - $sq_per_len /2)'; 
	coordinates = 0, 0, '$sq_per_len + ($target_coord - $sq_per_len /2)', '($sq_per_len + ($target_coord - $sq_per_len /2)) * (-1)'; 
	coordinates = 0, 0, '($sq_per_len + ($target_coord - $sq_per_len /2)) * (-1)', '($sq_per_len + ($target_coord - $sq_per_len /2)) * (-1)';
   coordinates = 0, 0, '($sq_per_len + ($target_coord - $sq_per_len /2)) * (-1)', '($sq_per_len + ($target_coord - $sq_per_len /2))';
	line_width = 5;
	line_color = 50, 50, 50;
}line;

$fs_n = 60;
$fs = 40;

text{
	caption = "-4"; 
	font_size = $fs_n;
	font_color = 50, 50, 50;
	background_color = 255, 255, 255;
	transparent_color = 255, 255, 255;
}text4line_0;
text{
	caption = "-3"; 
	font_size = $fs_n;
	font_color = 50, 50, 50;
	background_color = 255, 255, 255;
	transparent_color = 255, 255, 255;
}text4line_1;
text{
	caption = "-2"; 
	font_size = $fs_n;
	font_color = 50, 50, 50;
	background_color = 255, 255, 255;
	transparent_color = 255, 255, 255;
}text4line_2;
text{
	caption = "-1"; 
	font_size = $fs_n;
	font_color = 50, 50, 50;
	background_color = 255, 255, 255;
	transparent_color = 255, 255, 255;
}text4line_3;
text{
	caption = "+1"; 
	font_size = $fs_n;
	font_color = 50, 50, 50;
	background_color = 255, 255, 255;
	transparent_color = 255, 255, 255;
}text4line_4;
text{
	caption = "+2"; 
	font_size = $fs_n;
	font_color = 50, 50, 50;
	background_color = 255, 255, 255;
	transparent_color = 255, 255, 255;
}text4line_5;
text{
	caption = "+3"; 
	font_size = $fs_n;
	font_color = 50, 50, 50;
	background_color = 255, 255, 255;
	transparent_color = 255, 255, 255;
}text4line_6;
text{
	caption = "+4"; 
	font_size = $fs_n;
	font_color = 50, 50, 50;
	background_color = 255, 255, 255;
	transparent_color = 255, 255, 255;
}text4line_7;

text{
	caption = "+"; 
	font_size = 60;
	font_color = 100, 100, 100;
	background_color = 255, 255, 255;
	transparent_color = 255, 255, 255;
}cursor;

line_graphic {
	coordinates = '$sq_cen_len/2*(-1)', '$sq_cen_len/2*(-1)', '$sq_cen_len/2', '$sq_cen_len/2*(-1)', '$sq_cen_len/2', '$sq_cen_len/2', '$sq_cen_len/2*(-1)', '$sq_cen_len/2', '$sq_cen_len/2*(-1)', '$sq_cen_len/2*(-1)';
	line_width = 5;
	line_color = 10,10,10;
}sq_center;

box{
	width = $sq_cen_len;
	height = $sq_cen_len;
	color = 0,0,0;
}sq_center_fill;

line_graphic {
	coordinates = '$sq_per_len/2*(-1)', '$sq_per_len/2*(-1)', '$sq_per_len/2', '$sq_per_len/2*(-1)', '$sq_per_len/2', '$sq_per_len/2', '$sq_per_len/2*(-1)', '$sq_per_len/2', '$sq_per_len/2*(-1)', '$sq_per_len/2*(-1)';
	line_width = 5;
	line_color = 10,10,10;
}sq_per;

box{
	width = $sq_per_len;
	height = $sq_per_len;
	color = 180,180,180;
}sq_per_fill;

ellipse_graphic{
	ellipse_height = 170;
	ellipse_width = 170;
	color = 128, 128, 128;
}ellipse_center_fill;
ellipse_graphic{
	ellipse_height = 170;
	ellipse_width = 170;
	color = 128, 128, 128;
}ellipse_center_fill_isi;

annulus_graphic{
	inner_width = 170;
	inner_height = 170;
	outer_width = 180;
	outer_height = 180;
	color = 0, 0, 0;
}annulus_center_fill;

# picture determination------------------------------------------------------
picture{
    bitmap{ filename="stims_fixation.png"; height = $height ; width = $width; transparent_color = 255, 255, 255;};x=0; y=0;
}pic_Fix;

picture{
    bitmap{ filename="stims_fixation_noreport.png"; height = $height ; width = $width; transparent_color = 255, 255, 255;};
    x=0; y=0;
}pic_Fix_Rep;

picture{
    bitmap{ filename="stims_fixation_report.png"; height = $height ; width = $width; transparent_color = 255, 255, 255;};
    x=0; y=0;
}pic_Fix_Norep;

picture{
}pic_Color;

picture{
}pic_Blank;

picture{
    bitmap{ filename="stims_end.png"; height = $height ; width = $width; };
    x=0; y=0;
}pic_End;

$v_temp = '(($target_coord)+($target_coord)*($target_coord))';
$v1 = 'abs(sqrt($v_temp))*sin(67.5*3.1415/180)';
$v2 = 'abs(sqrt($v_temp-$v1*$v1))';

$vm = 1.3;

picture{
	box sq_per_fill; x='$target_coord * (-1)'; y='$target_coord * (-1)';
	line_graphic sq_per; x='$target_coord * (-1)'; y='$target_coord * (-1)';
	box sq_per_fill; x=$target_coord; y='$target_coord * (-1)';
	line_graphic sq_per; x=$target_coord; y='$target_coord * (-1)';
	box sq_per_fill; x=$target_coord; y=$target_coord;
	line_graphic sq_per; x=$target_coord; y=$target_coord;
	box sq_per_fill; x='$target_coord * (-1)'; y=$target_coord;
	line_graphic sq_per; x='$target_coord * (-1)'; y=$target_coord;
	
	line_graphic line; x=0; y=0;
	annulus_graphic annulus_center_fill; x=0; y=0; 
	ellipse_graphic ellipse_center_fill_isi; x=0; y=0; 

	text text4line_0; x='$v2*(-1)*$vm'; y='$v1*$vm';
	text text4line_1; x='$v1*(-1)*$vm'; y='$v2*$vm';
	text text4line_2; x='$v1*(-1)*$vm'; y='$v2*(-1)*$vm';
	text text4line_3; x='$v2*(-1)*$vm'; y='$v1*(-1)*$vm';
	text text4line_4; x='$v2*$vm'; y='$v1*(-1)*$vm';
	text text4line_5; x='$v1*$vm'; y='$v2*(-1)*$vm';
	text text4line_6; x='$v1*$vm'; y='$v2*$vm';
	text text4line_7; x='$v2*$vm'; y='$v1*$vm';
	text cursor; x = 0; y = 0;
}pic_eval;

picture{
	box sq_per_fill; x='$target_coord * (-1)'; y='$target_coord * (-1)';
	line_graphic sq_per; x='$target_coord * (-1)'; y='$target_coord * (-1)';
	box sq_per_fill; x=$target_coord; y='$target_coord * (-1)';
	line_graphic sq_per; x=$target_coord; y='$target_coord * (-1)';
	box sq_per_fill; x=$target_coord; y=$target_coord;
	line_graphic sq_per; x=$target_coord; y=$target_coord;
	box sq_per_fill; x='$target_coord * (-1)'; y=$target_coord;
	line_graphic sq_per; x='$target_coord * (-1)'; y=$target_coord;
	
	line_graphic line; x=0; y=0;

	annulus_graphic annulus_center_fill; x=0; y=0; 
	ellipse_graphic ellipse_center_fill_isi; x=0; y=0; 

	text text4line_0; x='$v2*(-1)*$vm'; y='$v1*$vm';
	text text4line_1; x='$v1*(-1)*$vm'; y='$v2*$vm';
	text text4line_2; x='$v1*(-1)*$vm'; y='$v2*(-1)*$vm';
	text text4line_3; x='$v2*(-1)*$vm'; y='$v1*(-1)*$vm';
	text text4line_4; x='$v2*$vm'; y='$v1*(-1)*$vm';
	text text4line_5; x='$v1*$vm'; y='$v2*(-1)*$vm';
	text text4line_6; x='$v1*$vm'; y='$v2*$vm';
	text text4line_7; x='$v2*$vm'; y='$v1*$vm';
	text cursor; x = 0; y = 0;
}pic_eval_noreport;
 
picture{
	ellipse_graphic ellipse_center_fill_isi; x=0; y=0; 
}pic_ISI;

picture{
	ellipse_graphic ellipse_center_fill; x=0; y=0; 
}pic_Afeval;

picture{
	ellipse_graphic ellipse_center_fill; x=0; y=0; 
}pic_Afeval_noreport;

picture{
	text cursor; 
	x = 0; y = 0;
}mouse_pic;

# trial determination ------------------------------------------------------
trial{
	stimulus_event{
		picture pic_Fix;
		code = "TrialStBlank";
	}event_st_Blank;
}trial_st_Blank;

trial{
	stimulus_event{
		picture pic_Fix;
		code = "BlockStBlank";
	}event_block_st_Blank;
}block_st_Blank;

trial{
		stimulus_event{
		picture pic_Fix;
		code = "Blank";
	}event_Blank;
}trial_Blank;

trial{
		stimulus_event{
		picture pic_Fix;
		code = "ITI";
	}event_ITI_First;
}trial_ITI_First;	

trial{
		stimulus_event{
		picture pic_Fix;
		code = "ITI";
	}event_ITI;
}trial_ITI;	

trial{
	trial_duration = 1000; 
	stimulus_event{
		picture pic_Fix;
		code = "First_Fix";
      stimulus_time_in = 0;     
      stimulus_time_out = 1000;
	}event_Fix_First;
}trial_Fix_First;

trial{
	trial_duration = 1000; 
	stimulus_event{
		picture pic_Fix;
		code = "Fix";
      stimulus_time_in = 0;     
      stimulus_time_out = 1000;
	}event_Fix;
}trial_Fix;

trial{
	trial_duration = 1000;
	stimulus_event{
		picture pic_Fix_Rep;
		code = "Fix_Rep";
      stimulus_time_in = 0;     
      stimulus_time_out = 1000;
	}event_Fix_Rep;
}trial_Fix_Rep;
trial{
	trial_duration = 1000; 
	stimulus_event{
		picture pic_Fix_Norep;
		code = "Fix_Norep";
      stimulus_time_in = 0;     
      stimulus_time_out = 1000;
	}event_Fix_Norep;
}trial_Fix_Norep;

trial{
	stimulus_event{
		picture pic_Fix;
		code = "Fix_aftercolor_First";
	}event_Fix_aftercolor_First;
}trial_Fix_aftercolor_First;

trial{
	trial_duration = 1000;
	stimulus_event{
		picture pic_Fix;
		code = "Fix_aftercolor";
      stimulus_time_in = 0;
      stimulus_time_out = 1000;
	}event_Fix_aftercolor;
}trial_Fix_aftercolor;

trial{
	trial_duration = 300 ;
	trial_mri_pulse = 1;
	stimulus_event{
		picture pic_Color;
		code = "PicColor";
      stimulus_time_in = 0;     
      stimulus_time_out = 300; 
	}event_Color;
}trial_Color;

/*stimulus (evaluation)*/
trial{
	trial_mri_pulse = 1;
		stimulus_event{
		picture pic_eval;
		code = "PicEval";
		target_button = 1;
	}event_Eval;
}trial_Eval;

trial{
	trial_mri_pulse = 1;
		stimulus_event{
		picture pic_eval;
		code = "PicEval_res";
		target_button = 1;
	}event_Eval_res;
}trial_Eval_res;

trial{
	trial_mri_pulse = 1;
	stimulus_event{
	picture pic_eval_noreport;
	code = "PicEval_noreport";
	target_button = 1;
	}event_Eval_noreport;
}trial_Eval_noreport;

trial{
	trial_duration = 2000;
	trial_mri_pulse = 1;
		stimulus_event{
		picture pic_ISI;
		code = "PicISI";
	}event_ISI;
}trial_ISI;

trial{
	trial_duration = 300; 
	trial_mri_pulse = 1;
		stimulus_event{
		picture pic_Afeval;
		code = "PicAfEval";
      stimulus_time_in = 0;     
      stimulus_time_out = 300;
	}event_AfEval;
}trial_AfEval;

trial{
	trial_duration = 300; 
	trial_mri_pulse = 1;
		stimulus_event{
		picture pic_Afeval_noreport;
		code = "PicAfEval_noreport";
      stimulus_time_in = 0;     
      stimulus_time_out = 300; 
	}event_AfEval_noreport;
}trial_AfEval_noreport;


############################################################################
begin_pcl;
string version = "0212"; string block_name = "block1_CB2";
double jiti;
int max_x = display_device.width() / 2;
int min_x = -max_x;
int max_y = display_device.height() / 2;
int min_y = -max_y;
int cor_x = 200; 
int sq_cen_len = 150;
int sq_per_len = 300;
int target_coord = 180;

int area_max = target_coord - sq_per_len/2 + sq_per_len;
int area_min = target_coord - sq_per_len/2;

int TR = 1000; #(ms)
double hold_t,hold_t4noreport, hold_t_end;

preset string subject_name;

mouse mse = response_manager.get_mouse(1);
int response1 = response_manager.total_response_count(1);
int response2 = response_manager.total_response_count(2);

sub bool resp (int button, int current_count)
begin
	if response_manager.total_response_count(button) > current_count then
		return true
	end;
	return false;
end;

sub wait_for_pulse(int pulse_num)
begin
	loop until pulse_manager.main_pulse_count() > pulse_num
	begin
	end;
end;

int n_trial = 82;

array<int> conditions[82];
array<int> jits[82];
array<int> report[82];
array<int> onsets[82];
conditions[1]=9;	jits[1]=0;	report[1]=9999;	onsets[1]=31;
conditions[2]=2;	jits[2]=0;	report[2]=2;	onsets[2]=34;
conditions[3]=8;	jits[3]=500;	report[3]=1;	onsets[3]=44;
conditions[4]=5;	jits[4]=500;	report[4]=2;	onsets[4]=54;
conditions[5]=1;	jits[5]=500;	report[5]=2;	onsets[5]=64;
conditions[6]=8;	jits[6]=0;	report[6]=2;	onsets[6]=74;
conditions[7]=4;	jits[7]=500;	report[7]=1;	onsets[7]=84;
conditions[8]=8;	jits[8]=500;	report[8]=2;	onsets[8]=94;
conditions[9]=6;	jits[9]=500;	report[9]=1;	onsets[9]=104;
conditions[10]=4;	jits[10]=0;	report[10]=1;	onsets[10]=114;
conditions[11]=7;	jits[11]=500;	report[11]=2;	onsets[11]=124;
conditions[12]=3;	jits[12]=0;	report[12]=1;	onsets[12]=134;
conditions[13]=9;	jits[13]=0;	report[13]=1;	onsets[13]=144;
conditions[14]=8;	jits[14]=0;	report[14]=1;	onsets[14]=154;
conditions[15]=7;	jits[15]=0;	report[15]=2;	onsets[15]=164;
conditions[16]=8;	jits[16]=500;	report[16]=1;	onsets[16]=174;
conditions[17]=8;	jits[17]=0;	report[17]=2;	onsets[17]=184;
conditions[18]=9;	jits[18]=500;	report[18]=2;	onsets[18]=194;
conditions[19]=1;	jits[19]=0;	report[19]=1;	onsets[19]=204;
conditions[20]=3;	jits[20]=500;	report[20]=1;	onsets[20]=214;
conditions[21]=4;	jits[21]=500;	report[21]=1;	onsets[21]=224;
conditions[22]=4;	jits[22]=0;	report[22]=2;	onsets[22]=234;
conditions[23]=2;	jits[23]=500;	report[23]=1;	onsets[23]=244;
conditions[24]=9;	jits[24]=500;	report[24]=1;	onsets[24]=254;
conditions[25]=6;	jits[25]=0;	report[25]=2;	onsets[25]=264;
conditions[26]=8;	jits[26]=500;	report[26]=2;	onsets[26]=274;
conditions[27]=3;	jits[27]=0;	report[27]=1;	onsets[27]=284;
conditions[28]=3;	jits[28]=500;	report[28]=1;	onsets[28]=294;
conditions[29]=2;	jits[29]=0;	report[29]=1;	onsets[29]=304;
conditions[30]=7;	jits[30]=0;	report[30]=1;	onsets[30]=314;
conditions[31]=7;	jits[31]=500;	report[31]=1;	onsets[31]=324;
conditions[32]=9;	jits[32]=0;	report[32]=2;	onsets[32]=334;
conditions[33]=4;	jits[33]=500;	report[33]=2;	onsets[33]=344;
conditions[34]=1;	jits[34]=500;	report[34]=1;	onsets[34]=354;
conditions[35]=1;	jits[35]=0;	report[35]=1;	onsets[35]=364;
conditions[36]=6;	jits[36]=0;	report[36]=1;	onsets[36]=374;
conditions[37]=6;	jits[37]=500;	report[37]=2;	onsets[37]=384;
conditions[38]=3;	jits[38]=500;	report[38]=2;	onsets[38]=394;
conditions[39]=6;	jits[39]=500;	report[39]=1;	onsets[39]=404;
conditions[40]=5;	jits[40]=0;	report[40]=1;	onsets[40]=414;
conditions[41]=5;	jits[41]=500;	report[41]=1;	onsets[41]=424;
conditions[42]=7;	jits[42]=0;	report[42]=1;	onsets[42]=434;
conditions[43]=4;	jits[43]=0;	report[43]=1;	onsets[43]=444;
conditions[44]=6;	jits[44]=0;	report[44]=2;	onsets[44]=454;
conditions[45]=1;	jits[45]=0;	report[45]=2;	onsets[45]=464;
conditions[46]=4;	jits[46]=0;	report[46]=2;	onsets[46]=474;
conditions[47]=3;	jits[47]=0;	report[47]=2;	onsets[47]=484;
conditions[48]=7;	jits[48]=500;	report[48]=2;	onsets[48]=494;
conditions[49]=5;	jits[49]=0;	report[49]=2;	onsets[49]=504;
conditions[50]=4;	jits[50]=500;	report[50]=2;	onsets[50]=514;
conditions[51]=9;	jits[51]=0;	report[51]=1;	onsets[51]=524;
conditions[52]=5;	jits[52]=0;	report[52]=1;	onsets[52]=534;
conditions[53]=8;	jits[53]=0;	report[53]=1;	onsets[53]=544;
conditions[54]=1;	jits[54]=500;	report[54]=1;	onsets[54]=554;
conditions[55]=2;	jits[55]=500;	report[55]=2;	onsets[55]=564;
conditions[56]=3;	jits[56]=500;	report[56]=2;	onsets[56]=574;
conditions[57]=5;	jits[57]=500;	report[57]=2;	onsets[57]=584;
conditions[58]=9;	jits[58]=500;	report[58]=2;	onsets[58]=594;
conditions[59]=9;	jits[59]=500;	report[59]=1;	onsets[59]=604;
conditions[60]=7;	jits[60]=500;	report[60]=1;	onsets[60]=614;
conditions[61]=2;	jits[61]=0;	report[61]=2;	onsets[61]=624;
conditions[62]=4;	jits[62]=0;	report[62]=2;	onsets[62]=634;
conditions[63]=5;	jits[63]=500;	report[63]=1;	onsets[63]=644;
conditions[64]=2;	jits[64]=500;	report[64]=1;	onsets[64]=654;
conditions[65]=1;	jits[65]=0;	report[65]=1;	onsets[65]=664;
conditions[66]=7;	jits[66]=0;	report[66]=1;	onsets[66]=674;
conditions[67]=6;	jits[67]=0;	report[67]=1;	onsets[67]=684;
conditions[68]=7;	jits[68]=0;	report[68]=2;	onsets[68]=694;
conditions[69]=1;	jits[69]=500;	report[69]=2;	onsets[69]=704;
conditions[70]=9;	jits[70]=0;	report[70]=2;	onsets[70]=714;
conditions[71]=3;	jits[71]=0;	report[71]=2;	onsets[71]=724;
conditions[72]=8;	jits[72]=0;	report[72]=2;	onsets[72]=734;
conditions[73]=2;	jits[73]=500;	report[73]=2;	onsets[73]=744;
conditions[74]=2;	jits[74]=0;	report[74]=2;	onsets[74]=754;
conditions[75]=5;	jits[75]=0;	report[75]=2;	onsets[75]=764;
conditions[76]=3;	jits[76]=0;	report[76]=1;	onsets[76]=774;
conditions[77]=1;	jits[77]=0;	report[77]=2;	onsets[77]=784;
conditions[78]=5;	jits[78]=0;	report[78]=1;	onsets[78]=794;
conditions[79]=6;	jits[79]=500;	report[79]=2;	onsets[79]=804;
conditions[80]=2;	jits[80]=0;	report[80]=1;	onsets[80]=814;
conditions[81]=6;	jits[81]=0;	report[81]=2;	onsets[81]=824;
conditions[82]=9;	jits[82]=0;	report[82]=1;	onsets[82]=834;

/* log file setting */
string DataFname;
DataFname = "ColorSimilarityfMRI_" + version + "_" + subject_name + "_" + block_name + "_" + date_time("yyyymmdd_hhnnss") ;
output_file out_data = new output_file;
out_data.open( DataFname + ".txt" );

out_data.print("Trial");						out_data.print("  ");
out_data.print("Report");					out_data.print("  ");   
out_data.print("Color");					out_data.print("  ");   
out_data.print("time_fix_Trial1");							out_data.print("  ");   
out_data.print("time_fix");					out_data.print("  ");   
out_data.print("time_color");				out_data.print("  ");   
out_data.print("p_fix");						out_data.print("  ");   
out_data.print("p_color");					out_data.print("  ");     
out_data.print(" ");							out_data.print("  ");
out_data.print("startpulse");				out_data.print("  ");
out_data.print("ep_fix");			out_data.print("  ");  
out_data.print("ep_color");		out_data.print("  ");
out_data.print("ep_fix_aftercolor");			out_data.print("  "); 
out_data.print("ep_eval");				out_data.print("  ");  
out_data.print("ep_sel_s");			out_data.print("  ");
out_data.print("ep_sel_sr");			out_data.print("  ");
out_data.print("ep_ISI");			out_data.print("  "); 
out_data.print("ep_afeval");			out_data.print("  ");
out_data.print("ep_ITI");			out_data.print("  "); 
out_data.print("Data4SPM->");			out_data.print("  ");
out_data.print("startpulse_spm");				out_data.print("  ");
out_data.print("ep_fix_spm");			out_data.print("  ");  
out_data.print("ep_color_spm");		out_data.print("  ");
out_data.print("ep_fix_aftercolor_spm");			out_data.print("  "); 
out_data.print("ep_eval_spm");				out_data.print("  ");  
out_data.print("ep_sel_s_spm");			out_data.print("  ");
out_data.print("ep_sel_sr_spm");			out_data.print("  ");
out_data.print("ep_ISI_spm");			out_data.print("  "); 
out_data.print("ep_afeval_spm");			out_data.print("  ");
out_data.print("ep_ITI_spm");			out_data.print("  "); 
out_data.print("Data4BahavAna->");			out_data.print("  ");
out_data.print("Report2");					out_data.print("  ");
out_data.print("color_PrevTrial");			out_data.print("  ");
out_data.print("color_CurrTrial");			out_data.print("  ");
out_data.print("res_sel");						out_data.print("  "); 
out_data.print("RT_move");			out_data.print("  ");
out_data.print("RT_select");			out_data.print("  ");
out_data.print("res_x");								out_data.print("  "); 
out_data.print("res_y");					out_data.print("  "); 
out_data.print(" ");							out_data.print("  ");

out_data.print("\n");

int res_temp = 0;
int res_c = 0;
int res_n = 0;
int total = 0;
int RT = 0;
int check1, check2 = 0;
int pc = 0;
int x1, y1, res_x, res_y;
int res_sel = 90;
double p_fix, p_colorstim, p_fix_aftercolor, p_eval, p_sel_s, p_sel_sr, p_ISI, p_Afeval, p_ITIstim; # MM added p_ISI and changed from blank to ITI
double ep_fix, ep_colorstim, ep_fix_aftercolor, ep_eval, ep_sel_s, ep_sel_sr, ep_afeval, ep_ISI, ep_ITIstim; # MM added ep_ISI and changed from blank to ITI
double t_first_fix, t_fix, t_color, t_fix_aftercolor, t_eval, t_sel_s, t_sel_sr, t_ISI, t_afeval, t_ITI;  # MM added t_ISI and changed from blank to ITI
double dur_fix, dur_color, dur_fix_aftercolor, dur_eval, dur_sel_s, dur_sel_sr, dur_ISI, dur_afeval, dur_ITI; # MM added dur_ISI and changed from blank to ITI

block_st_Blank.set_mri_pulse(1);

block_st_Blank.present();

loop int current_trial = 0 until current_trial >= n_trial begin
	
	current_trial = current_trial + 1 ; 
	
	if current_trial == 1 then
		trial_st_Blank.set_mri_pulse(onsets[current_trial]);
		trial_st_Blank.present();
		wait_interval(jits[current_trial]);
		trial_Fix_First.present();
		p_fix = double(pulse_manager.main_pulse_count());
		stimulus_data last_fix = stimulus_manager.last_stimulus_data();
		t_first_fix = last_fix.time_double();	
		dur_fix = t_first_fix - double(pulse_manager.main_pulse_time(int(p_fix)));
/*reg1*/	ep_fix = p_fix + (dur_fix/TR);
	else
		trial_st_Blank.set_mri_pulse(onsets[current_trial]);
		trial_st_Blank.present();
		wait_interval(jits[current_trial]);
		if report[current_trial]==1 then
			trial_Fix_Rep.present();
		elseif report[current_trial]==2 then
			trial_Fix_Norep.present();	
		end;
		p_fix = double(pulse_manager.main_pulse_count());
		stimulus_data last_fix = stimulus_manager.last_stimulus_data();
		t_fix = last_fix.time_double();	
		dur_fix = t_fix - double(pulse_manager.main_pulse_time(int(p_fix)));
/*reg1*/	ep_fix = p_fix + (dur_fix/TR);
	end;

	pic_Color.add_part(ary_Color[conditions[current_trial]],0,0);
	trial_Color.present();
	p_colorstim = pulse_manager.main_pulse_count();
	stimulus_data last_color = stimulus_manager.last_stimulus_data();
	t_color = last_color.time_double();	
	dur_color = t_color - double(pulse_manager.main_pulse_time(int(p_colorstim)));
/*reg2*/ep_colorstim = p_colorstim + (dur_color/TR);

	if current_trial == 1 then
		trial_Fix_aftercolor_First.present();

	else
		trial_Fix_aftercolor.present();
	end;
	p_fix_aftercolor = pulse_manager.main_pulse_count();
	stimulus_data last_fix_aftercolor = stimulus_manager.last_stimulus_data();
	t_fix_aftercolor = last_fix_aftercolor.time_double();	
	dur_fix_aftercolor = t_fix_aftercolor - double(pulse_manager.main_pulse_time(int(p_fix_aftercolor)));
/*reg3*/ep_fix_aftercolor = p_fix_aftercolor + (dur_fix_aftercolor/TR);
		
	if current_trial > 1 then
		RT=last_color.reaction_time();
		res_c = response_manager.response_count();
		mse.set_xy( 0, 0 );
		hold_t = clock.time_double() + 4000;
		hold_t4noreport = clock.time_double() + 4000;

		loop
		until (res_temp > res_c && res_sel < 10 || clock.time_double() > hold_t) || (report[current_trial] == 2 && clock.time_double() > hold_t4noreport)
		begin
			res_temp = response_manager.response_count();
			mse.set_min_max( 1, -area_max, area_max);
			mse.set_min_max( 2, -area_max, area_max); 
			mse.set_restricted( 1, true );
			mse.set_restricted( 2, true );
			mse.poll();
			x1 = mse.x();	
			y1 = mse.y();
			
			if report[current_trial] == 1 then
				pic_eval.set_part_x( 20, x1 );
				pic_eval.set_part_y( 20, y1 ); 	
				trial_Eval.present();
			elseif report[current_trial] == 2 then
				trial_Eval_noreport.present();
			end;
			
			if check1 == 0 then
				p_eval = pulse_manager.main_pulse_count();
				stimulus_data last_eval = stimulus_manager.last_stimulus_data();
				t_eval = last_eval.time_double();	
				dur_eval = t_eval - double(pulse_manager.main_pulse_time(int(p_eval)));
/*reg4*/		ep_eval = p_eval + (dur_eval/TR);
 				check1 = check1 + 1;
			end;
			if (x1 != 0 || y1 != 0) && check2 == 0 then
				p_sel_s = pulse_manager.main_pulse_count();
				stimulus_data last_sel_s = stimulus_manager.last_stimulus_data();
				t_sel_s = last_sel_s.time_double();	
				dur_sel_s = t_sel_s - double(pulse_manager.main_pulse_time(int(p_sel_s)));
/*reg5*/		ep_sel_s = p_sel_s + (dur_sel_s/TR);
				check2 = check2 + 1;
			elseif (x1 == 0 && y1 == 0) && check2 == 0 then
				p_sel_s = 9999; 
				t_sel_s = 9999;
				dur_sel_s = 9999;
				ep_sel_s = 9999;
			end;
			res_x = x1; 
			res_y = y1; 
			
			if res_x >= area_min && res_temp > res_c then ##1,2,3,4
				if res_y >= area_min then #3,4
					if abs(res_x) < abs(res_y) then 
						res_sel = 4;
					elseif abs(res_x) > abs(res_y) then 
						res_sel = 3;
					end;
				elseif res_y <= -area_min then #1,2
					if abs(res_x) > abs(res_y) then 
						res_sel = 2;
					elseif abs(res_x) < abs(res_y) then 
						res_sel = 1;
					end;
				else
					res_sel = 8000; # clicked at the out of range
					res_c = 0;
				end;
			elseif res_x <= -area_min && res_temp > res_c then ##-4,-3,-2,-1
				if res_y >= area_min then #-4,-3
					if abs(res_x) < abs(res_y) then 
						res_sel = -4;
					elseif abs(res_x) > abs(res_y) then 
						res_sel = -3;
					end;
				elseif res_y <= -area_min then #-2,-1
					if abs(res_x) > abs(res_y) then 
						res_sel = -2;
					elseif abs(res_x) < abs(res_y) then 
						res_sel = -1;
					end;
				else
					res_sel = 8000; # c
					res_c = 0;
				end;
			elseif res_x != 0 || res_x != 0 then 
				res_sel = 9000; # moved cursor, but did not click
				res_c = 0;
			else
				res_sel = 9999; # did not move and click
				res_c = 0;
			end;
		end; 
		
		pic_eval.remove_part(20);
		trial_Eval_res.present();
		if res_sel < 10 then
			p_sel_sr = pulse_manager.main_pulse_count();
			stimulus_data last_sel_sr = stimulus_manager.last_stimulus_data();
			t_sel_sr = last_sel_sr.time_double();	
			dur_sel_sr = t_sel_sr - double(pulse_manager.main_pulse_time(int(p_sel_sr)));
/*reg6*/	ep_sel_sr = p_sel_sr + (dur_sel_sr/TR);
		else
			p_sel_sr = 9999;
			t_sel_sr = 9999;
			dur_sel_sr = 9999;
			ep_sel_sr = 9999;
		end;
		
		loop until (clock.time_double() > hold_t)
		begin end;
		
		trial_ISI.present();
		p_ISI = pulse_manager.main_pulse_count();
		stimulus_data last_ISI = stimulus_manager.last_stimulus_data();
		t_ISI = last_ISI.time_double();
		dur_ISI = t_ISI - double(pulse_manager.main_pulse_time(int(p_ISI)));
/* reg7*/ep_ISI = p_ISI + (dur_ISI/TR);

		if report[current_trial] == 1 then
			pic_Afeval.add_part(ary_eval_Color[conditions[current_trial]],0,0);
			trial_AfEval.present();
		elseif report[current_trial] == 2 then
			pic_Afeval_noreport.add_part(ary_eval_Color[conditions[current_trial]],0,0);
			trial_AfEval_noreport.present();
		end;
		p_Afeval = pulse_manager.main_pulse_count();
		stimulus_data last_afeval = stimulus_manager.last_stimulus_data();
		t_afeval = last_afeval.time_double();	
		dur_afeval = t_afeval - double(pulse_manager.main_pulse_time(int(p_Afeval)));
/*reg8*/ep_afeval = p_Afeval + (dur_afeval/TR);
		
		res_c = 0; res_temp = 0; check1 = 0; check2 = 0;
		pic_eval.add_part(cursor, 0, 0);
		
	elseif current_trial == 1 then
		res_sel = 9999;
	end;

	if current_trial > 1 then
		trial_ITI.present();
	end;

	p_ITIstim = pulse_manager.main_pulse_count();
	stimulus_data last_ITI = stimulus_manager.last_stimulus_data();
	t_ITI = last_ITI.time_double();	
	dur_ITI = t_ITI - double(pulse_manager.main_pulse_time(int(p_ITIstim)));
/*reg10*/ep_ITIstim = p_ITIstim + (dur_ITI/TR);
	
	# the task will be ended in 20 s.
	if current_trial == 82 then
		hold_t_end = clock.time_double() + 20400;
		loop until (hold_t_end < clock.time_double())
		begin end;
	end;
	
	# Export variables as log
	out_data.print(current_trial);					out_data.print("  "); 
	out_data.print(report[current_trial]);					out_data.print("  ");   
	out_data.print(conditions[current_trial]);	out_data.print("  ");
   out_data.print(t_first_fix);								out_data.print("  "); 
	out_data.print(t_fix);								out_data.print("  "); 
	out_data.print(t_color);								out_data.print("  "); 
	out_data.print(p_fix);								out_data.print("  ");   
	out_data.print(p_colorstim);						out_data.print("  ");       
	out_data.print(" ");								out_data.print("  "); 
	
	out_data.print(onsets[current_trial]);								out_data.print("  ");
/*1*/ out_data.print(ep_fix);								out_data.print("  ");  
/*2*/	out_data.print(ep_colorstim);								out_data.print("  "); 
/*3*/	out_data.print(ep_fix_aftercolor);								out_data.print("  ");   
/*4*/	out_data.print(ep_eval);								out_data.print("  ");  
/*5*/	out_data.print(ep_sel_s);								out_data.print("  "); 
/*6*/	out_data.print(ep_sel_sr);								out_data.print("  "); 
/*7*/	out_data.print(ep_ISI);								out_data.print("  ");   
/*9*/	out_data.print(ep_afeval);								out_data.print("  ");   
/*10*/out_data.print(ep_ITIstim);								out_data.print("  "); 
   	out_data.print("->");								out_data.print("  "); 
# Data4SPM
		out_data.print(onsets[current_trial]-1);								out_data.print("  ");
/*1*/ out_data.print(ep_fix-1);								out_data.print("  ");  
/*2*/	out_data.print(ep_colorstim-1);								out_data.print("  "); 
/*3*/	out_data.print(ep_fix_aftercolor-1);								out_data.print("  ");   
/*4*/	out_data.print(ep_eval-1);								out_data.print("  ");  
/*5*/	out_data.print(ep_sel_s-1);								out_data.print("  "); 
/*6*/	out_data.print(ep_sel_sr-1);								out_data.print("  "); 
/*7*/	out_data.print(ep_ISI-1);								out_data.print("  ");
/*9*/	out_data.print(ep_afeval-1);								out_data.print("  ");   
/*10*/	out_data.print(ep_ITIstim-1);								out_data.print("  "); 
# Data4BahavAna
		out_data.print("->");								out_data.print("  "); 
		out_data.print(report[current_trial]);					out_data.print("  "); 
		if current_trial == 1 then
			out_data.print(9999);	out_data.print("  ");
		else
			out_data.print(conditions[current_trial-1]);	out_data.print("  ");
		end;
		
		out_data.print(conditions[current_trial]);	out_data.print("  ");
		out_data.print(res_sel);							out_data.print("  "); 
		out_data.print((ep_ISI-ep_sel_s)*1000);	out_data.print("  ");
		out_data.print((ep_ISI-ep_sel_sr)*1000);	out_data.print("  ");
		out_data.print(res_x);								out_data.print("  ");   
		out_data.print(res_y);								out_data.print("  ");  
		out_data.print("\n");
end;
