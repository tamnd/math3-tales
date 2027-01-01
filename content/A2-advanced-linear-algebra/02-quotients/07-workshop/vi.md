---
title: Gian lò ngày chủ nhật
form: 2
quote: "Hôm nay thứ gì cũng nhìn thấy được. Xin đừng nhìn hết, thứ hai còn phải dùng lại."
by: "Giấy dán trong thang máy, ngày lau lò"
---

Hóa ra gian lò hơi có một bức tường cuối, và bức tường ấy màu xanh lá cây.

Chủ nhật là ngày lau lò nên không có hơi nước. Tấm mành đã được cuốn lên, ai muốn cứ cúi đầu chui qua mà sang phía bên kia. Ngọn đèn vẫn cháy ở cuối gian, chiếc đinh đồng lấp lánh trên sàn, còn trên ghế đẩu có một tờ giấy kẻ ô, một túi đậu và bảy đồng xu. Ai ghé vào cũng được thử. Thí nghiệm nào cũng hỏi lại đúng câu hỏi của cả chương. Ta hẹn nhau bỏ qua những khác biệt nào?

## Phòng thí nghiệm

Lời giải nằm ở sau phần câu đố. Bạn hãy ghi điều mình đoán ra giấy rồi hẵng lật tới đó.

### 1. Hai người không tin nhau

Trên sàn, mỗi vệt sáng được tính là một vật. Mọi chỗ $(x,y)$ trên cùng một vệt có chung con số $2y-x$, tức số nan của chúng. Bây giờ có người mang tới một quy tắc cho các chỗ đứng, chẳng hạn "bước ngang một bước". Quy tắc ấy có dùng được cho cả vệt sáng không? Dùng được khi hai người xuất phát trên cùng một vệt bao giờ cũng dừng trên cùng một vệt. Còn nếu có lúc họ dừng trên hai vệt khác nhau thì mỗi người làm ra một kết quả, và quy tắc chẳng cho ta biết gì về vệt sáng cả.

Oliver xuất phát từ $(1,1)$, Alice xuất phát từ một chỗ khác của nan 1. Có sáu quy tắc cần thử:

| Quy tắc | Chỗ $(x,y)$ chuyển tới |
|---|---|
| Bước ngang một bước | $(x,y+1)$ |
| Kéo giãn không đều | $(2x,3y)$ |
| Soi gương | $(x,-y)$ |
| Tráo đổi lớn | $(4y,x)$ |
| Đẩy nghiêng | $(x+y,y)$ |
| Dồn về một hàng | $(x-2y,0)$ |

::: {.play #two-walkers}
![](figs/01-vi.svg)

**Trong sáu quy tắc, những quy tắc nào dùng được cho vệt sáng?** Chọn một quy tắc, nói "dùng được" hoặc "hỏng", rồi mới cho hai bạn đi. Sau đó đặt Alice vào chỗ khác trên vệt ấy và xem có gì thay đổi không.

Trên giấy thì làm thế này. Vẽ sàn nhà lên giấy kẻ ô, kẻ đường thẳng qua $(-3,-1)$, $(-1,0)$, $(1,1)$ và $(3,2)$. Một người làm Oliver, đứng ở $(1,1)$. Người kia làm Alice, đứng ở một trong những chỗ còn lại. Cả hai cùng làm theo một quy tắc, không cho nhau xem, rồi mỗi người tính $2y-x$ ở chỗ mình dừng. So hai con số với nhau. Nếu chơi một mình thì bạn làm Oliver trước, làm Alice sau.
:::

Hai con số bằng nhau là dấu hiệu tốt, nhưng chưa phải chứng minh, vì trên vệt còn nhiều chỗ khác ngoài hai chỗ vừa thử, và trên sàn còn nhiều vệt khác. Muốn chứng minh thì nhìn vào bước đi từ người này sang người kia. Nếu hai người ở trên cùng một vệt, bước ấy luôn là một bội của $(2,1)$, và đó là những bước ta hẹn nhau bỏ qua. Quy tắc biến bước $(2,1)$ thành gì?

### 2. Chín hạt đậu trên bàn

Cần có chín hạt đậu khô, một tờ giấy và một con mắt. Xếp đậu thành ba hàng, mỗi hàng ba hạt, hạt nọ cách hạt kia năm xen-ti-mét. Bây giờ hạ đầu xuống cho mắt ngang mặt bàn, nhắm mắt kia lại và nhìn là là qua tờ giấy. Hạt nào nằm đúng sau lưng một hạt khác thì bị che.

Nhìn thẳng dọc theo một hàng thì hạt đầu che hai hạt sau. Có ba hàng, nên ba hạt đứng trước, còn sáu hạt kia bị che. Hướng nhìn ấy là $(1,0)$. Hướng $(1,1)$ chạy chéo qua các ô vuông. Hướng $(2,1)$ là hướng ánh đèn của chúng ta: đi tới hai hạt, lệch sang một hạt. Hướng $(3,1)$ còn lệch ít hơn nữa: đi tới ba hạt mới lệch sang một hạt.

![Hình 1. Chín hạt đậu nhìn từ trên xuống, và bốn hướng nhìn.](figs/02-vi.svg)

Mắt ở gần quá nên mỗi lần chỉ ngắm được dọc theo một đường. Vậy hãy làm từng đường một. Chọn một hướng, lấy thước kẻ mọi đường thẳng theo hướng ấy có đi qua hạt đậu. Rồi lần lượt đặt mắt ở đầu từng đường và đếm hạt đứng trước mắt. Nó che hết những hạt khác trên đường của nó.

Theo từng hướng trong bốn hướng ấy, bạn đếm được mấy hạt? Có hướng nào thấy đủ cả chín không?

Nhìn dọc theo một hướng cũng là hẹn nhau bỏ qua những bước đi theo hướng đó. Mấy hạt đậu trên bàn vẫn y nguyên, chẳng ai lấy đi hạt nào. Thứ bạn đếm được là các lớp kề có đậu nằm trên.

### 3. Bảy đồng xu và một người bạn

Hôm thứ tư, một hàng bảy ngọn đèn đã tự mách ngọn nào bị nhìn nhầm. Đem đồng xu thay cho đèn, ta có một trò ảo thuật. Xếp bảy đồng xu thành hàng, đánh số từ 1 đến 7. Ghi ba nhóm ra một mảnh giấy:

| Nhóm | Các đồng xu | Giá trị |
|---|---|---:|
| A | 4, 5, 6, 7 | 4 |
| B | 2, 3, 6, 7 | 2 |
| C | 1, 3, 5, 7 | 1 |

1. Người bạn lật các đồng xu sấp ngửa tùy thích.
2. Bạn đếm số đồng ngửa trong từng nhóm. Nhóm nào có số lẻ đồng ngửa thì lấy giá trị của nhóm, nhóm nào có số chẵn thì lấy 0. Cộng ba kết quả. Nếu được 0 thì để yên tất cả. Nếu không, hãy lật đồng xu mang con số ấy.
3. Bạn quay mặt vào tường. Người bạn được lật một đồng, hoặc không lật đồng nào, và không nói gì.
4. Bạn đếm lại ba nhóm. Tổng chính là số của đồng xu vừa bị lật, còn số 0 nghĩa là chẳng đồng nào bị đụng tới.

Giả sử các đồng 2, 3 và 7 đang ngửa. Nhóm A có một đồng ngửa, lấy 4. Nhóm B có ba, lấy 2. Nhóm C có hai, lấy 0. Tổng là 6, vậy bạn lật đồng số 6.

![Hình 2. Đồng ngửa màu cam. Hàng trên là lúc người bạn vừa xếp xong. Hàng dưới là sau khi bạn lật đồng số 6. Bây giờ nhóm nào cũng có số chẵn đồng ngửa.](figs/03-vi.svg)

Người bạn có $2^7=128$ cách xếp sấp ngửa cho bảy đồng xu. Ở bước 2, lật một đồng có phải lúc nào cũng đủ không, hay có những hàng xấu buộc ta phải lật hai đồng?

## Câu đố

Mấy câu đầu dễ. Đến hai câu cuối thì được phép ngồi ghế đẩu.

1. Bốn cái xô đứng trên sàn tại $(4,1)$, $(0,-1)$, $(6,2)$ và $(1,0)$. Trên mành có mấy cái bóng?
2. Oliver đi một quãng tới nan 3, đi tiếp một quãng nữa tới nan 3, rồi một quãng tới nan $-2$. Cậu không nói mình đã chọn những quãng nào. Cậu dừng ở nan mấy, và ánh sáng ở chỗ cậu đứng chạm mành tại đâu?
3. Một cỗ máy nghe giai điệu ba nốt rồi ghi lại các quãng nhảy: $T(x,y,z)=(x-y,\,y-z,\,z-x)$. Những giai điệu nào bị nó coi là một? Nó có ghi ra được $(1,1,1)$ không? Ảnh của nó có mấy chiều?
4. Ta hẹn nhau bỏ qua hai bước $(1,1,0)$ và $(0,1,1)$. Hãy quên bước này trước, bước kia sau, và rút $(1,2,3)$ cho gọn hết mức. Còn lại con số nào, và khi nào hai danh sách có cùng con số ấy?
5. Kéo giãn sàn nhà $a$ lần theo chiều $x$ và $b$ lần theo chiều $y$. Với $a$ và $b$ nào thì đây là một quy tắc dùng được cho vệt sáng?
6. Trong trò đồng xu, người bạn ăn gian và lật cả đồng 3 lẫn đồng 5. Bạn sẽ nói số mấy? Bạn lật lại đồng ấy rồi đếm ba nhóm. Mọi thứ đã trở về như cũ chưa?
7. Ta hẹn nhau bỏ qua $x^3$ và mọi bội của nó. Khi ấy $(1+x)^5$ còn lại gì? Dùng kết quả để tính $1{,}01^5$ mà không phải nhân dài dòng. Không gian con mà ta bỏ qua có đối chiều bao nhiêu?
8. Giữa hai buồng nhỏ chỉ chứa $0$ có hai gian lớn, và dãy khớp tại mọi chỗ: $0\to U\to V\to0$. Bạn nói được gì về $U$ và $V$? Còn nếu chỉ có một gian, $0\to U\to0$, thì sao?
9. Ánh xạ $g(x,y)=2y-x$ cho mỗi chỗ số nan của nó. Từ số $n$, Oliver đi về chỗ $s(n)=(-n,0)$, còn Alice đi về chỗ $r(n)=(0,\tfrac12n)$. Chứng tỏ rằng cả hai đều là lát cắt của $g$. Hãy tách $(5,2)$ theo cả hai cách, thành một vector mà $g$ quên và một chỗ trên đường về. Đường về của ai dẫn tới mành?
10. Xét những dãy số dài vô tận, và hẹn nhau bỏ qua hữu hạn vị trí: hai dãy được coi là một nếu chúng chỉ khác nhau ở hữu hạn vị trí. Dãy $a$ có số $1$ ở mọi vị trí chẵn và số $0$ ở các vị trí khác. Dãy $b$ có số $1$ ở mọi vị trí chia hết cho $3$, dãy $c$ ở mọi vị trí chia hết cho $5$. Chứng tỏ rằng $ra+sb+tc$ chỉ được coi là $0$ khi cả ba số $r$, $s$, $t$ đều bằng $0$. Điều này cho biết gì về số chiều của không gian thương?

::: {.answers}
**Lời giải cho phòng thí nghiệm.**

Thí nghiệm 1. Cột thứ tư cho biết bước $(2,1)$ biến thành gì.

| Quy tắc | Oliver từ $(1,1)$ | Alice từ $(3,2)$ | Bước $(2,1)$ | Dùng cho vệt sáng |
|---|---|---|---|---|
| Bước ngang một bước | $(1,2)$, nan 3 | $(3,3)$, nan 3 | $(2,1)$ | được |
| Kéo giãn không đều | $(2,3)$, nan 4 | $(6,6)$, nan 6 | $(4,3)$ | không |
| Soi gương | $(1,-1)$, nan $-3$ | $(3,-2)$, nan $-7$ | $(2,-1)$ | không |
| Tráo đổi lớn | $(4,1)$, nan $-2$ | $(8,3)$, nan $-2$ | $(4,2)$ | được |
| Đẩy nghiêng | $(2,1)$, nan 0 | $(5,2)$, nan $-1$ | $(3,1)$ | không |
| Dồn về một hàng | $(-1,0)$, nan 1 | $(-1,0)$, nan 1 | $(0,0)$ | được |

Một quy tắc tuyến tính dùng được khi và chỉ khi nó biến bước $(2,1)$ thành một bội của $(2,1)$, vì khi ấy không bước nào của $W$ bị đưa ra khỏi $W$. Phép soi gương trông hiền lành mà hỏng. Phép tráo đổi lớn trông rắc rối mà dùng được. Quy tắc cuối đưa Oliver và Alice về cùng một chỗ, và như thế vẫn hợp lệ: $(0,0)$ cũng là một bội của $(2,1)$. Quy tắc đầu không tuyến tính vì nó dời cả chiếc đinh. Nhưng nó đẩy mọi chỗ đi cùng một bước, nên hiệu giữa hai người vẫn như trước.

Thí nghiệm 2. Số hạt đếm được lần lượt là 3, 5, 7 và 9. Theo hướng $(2,1)$ có hai cặp mà hạt này che hạt kia, nên $9-2=7$. Theo hướng $(3,1)$ thì không bước nào từ hạt này sang hạt kia là bội của hướng nhìn, vì một hàng ba hạt chỉ dài có hai bước. Vậy thấy đủ cả chín.

![Hình 3. Mắt thấy gì theo từng hướng trong bốn hướng. Mỗi chấm là một đường thẳng có đậu nằm trên, và con số trong chấm cho biết đường ấy có mấy hạt.](figs/04-vi.svg)

Thí nghiệm 3. Một đồng luôn đủ. Nếu tổng là 6 thì khi lật đồng số 6, hai nhóm A và B có chứa nó đều thay đổi, và sau đó không còn nhóm nào lẻ. Với số nào từ 1 đến 7 cũng vậy, vì đồng số $k$ nằm đúng trong những nhóm có giá trị cộng lại bằng $k$. Nói theo lời hôm thứ tư: các hàng có tổng 0 làm thành hạt nhân, hạt nhân có 8 lớp kề, và mỗi lớp kề có đúng một phần tử với nhiều nhất một đồng ngửa. Đó là dạng chuẩn của lớp ấy.

**Lời giải cho câu đố.**

1. Hai cái bóng. Các nan là $2-4=-2$, rồi $-2-0=-2$, rồi $4-6=-2$, và $0-1=-1$.
2. Ở nan $3+3-2=4$, chọn quãng nào cũng vậy. Ánh sáng ở chỗ cậu chạm mành cách chiếc đinh hai bước, tại $(0,2)$.
3. Những giai điệu hơn kém nhau một bội của $(1,1,1)$, tức là chỉ khác nhau ở độ cao. Ba quãng nhảy cộng lại luôn bằng $0$, mà $1+1+1=3$, nên nó không ghi ra được $(1,1,1)$. Ảnh có $3-1=2$ chiều, đó là mặt phẳng gồm mọi danh sách có tổng $0$.
4. Trừ $(1,1,0)$ một lần thì còn $(0,1,3)$. Trừ tiếp $(0,1,1)$ một lần thì còn $(0,0,2)$. Với $(x,y,z)$ bất kỳ, trước hết ta được $(0,y-x,z)$, sau đó được $(0,0,x-y+z)$. Vậy hai danh sách được coi là một khi và chỉ khi chúng có cùng $x-y+z$. Số chiều lần lượt là 3, 2, rồi 1.
5. Bước $(2,1)$ biến thành $(2a,b)$. Đây là một bội của $(2,1)$ khi và chỉ khi $a=b$. Vậy hai chiều phải được kéo giãn như nhau.
6. Bạn nói 6. Đồng 3 làm thay đổi nhóm B và C, đồng 5 làm thay đổi nhóm A và C. Nhóm C thay đổi hai lần, nên chỉ có A và B lẻ, và $4+2=6$. Lật tiếp đồng số 6 thì nhóm nào cũng chẵn trở lại, nhưng đã có ba đồng xu nằm khác lúc đầu. Trò này cần lời hứa "nhiều nhất một đồng".
7. Còn lại $1+5x+10x^2$. Với $x=0{,}01$ ta được $1+0{,}05+0{,}001=1{,}051$. Giá trị đúng là $1{,}0510100501$, và phần bị bỏ qua rất nhỏ vì $x^3$ chỉ bằng $0{,}000001$. Trong $a+bx+cx^2$ có ba số $a,b,c$ chọn tùy ý, nên đối chiều là 3.
8. Khớp tại $U$ nghĩa là ánh xạ từ $U$ sang $V$ chỉ quên $0$. Khớp tại $V$ nghĩa là nó đạt tới cả $V$. Vậy nó là một đẳng cấu, và $V$ là một bản sao của $U$. Nếu chỉ có một gian thì cả $U$ bị quên khi đi sang phải, mà từ bên trái chỉ có $0$ được gửi đến. Vậy $U$ bằng $0$.
9. Từ $(-n,0)$ ta được $2\cdot0+n=n$, từ $(0,\tfrac12n)$ ta được $n-0=n$. Cả hai ánh xạ đều tuyến tính, nên cả hai là lát cắt. Chỗ $(5,2)$ ở nan $4-5=-1$. Đường về của Oliver cho $s(-1)=(1,0)$, và $(5,2)=(4,2)+(1,0)$ với $(4,2)=2\cdot(2,1)$. Đường về của Alice cho $r(-1)=(0,-\tfrac12)$, và $(5,2)=(5,\tfrac52)+(0,-\tfrac12)$ với $(5,\tfrac52)=\tfrac52\cdot(2,1)$. Đường về của Alice dẫn tới mành, đúng điểm mà ánh sáng ở chỗ ấy chạm vào. Vậy sàn nhà là tổng trực tiếp của vệt sáng đi qua chiếc đinh và đường chân mành. Đường của Oliver, gồm mọi chỗ $(x,0)$, cũng làm được như thế.
10. Hãy nhìn các vị trí $2,4,8,16,\dots$ Ở đó $a$ có số $1$, còn $b$ và $c$ có số $0$. Trong dãy $ra+sb+tc$, tại mọi vị trí ấy ta đọc được số $r$, mà những vị trí ấy thì nhiều vô tận. Nếu dãy này được coi là $0$ thì $r=0$. Tương tự, các lũy thừa của $3$ cho $s=0$, các lũy thừa của $5$ cho $t=0$. Vậy lớp kề của ba dãy độc lập tuyến tính. Lấy bao nhiêu số nguyên tố cũng làm được như thế, mà số nguyên tố thì vô tận. Vậy không gian thương có số chiều vô hạn.
:::

## Sổ tay của cả chương

| Câu hỏi | Câu trả lời của chương | Khi nào phải dè chừng |
|---|---|---|
| Khi nào hai vật được coi là một? | Khi hiệu của chúng thuộc không gian con $W$. Mọi vật được coi là một với $v$ làm thành lớp kề $v+W$ | "Gần giống nhau" thì không truyền tiếp được |
| Tính với lớp kề ra sao? | $(u+W)+(v+W)=(u+v)+W$, và khi nhân với một số cũng vậy | Gặp quy tắc mới phải thử: kết quả có tùy vào cách chọn không? |
| $V/W$ lớn chừng nào? | $\dim V-\dim W$, tức đối chiều của $W$ | $V$ vô hạn chiều thì không trừ được. Khi ấy hãy đếm các điều kiện độc lập |
| Một ánh xạ tuyến tính biết gì? | $V/\ker T\cong\operatorname{im}T$: nó quên hạt nhân rồi đổi tên phần còn lại | Chỉ đọc được nó từ $V/W$ nếu nó bằng $0$ trên $W$ |
| Chia ra quên hai lượt có được không? | $(V/U)/(W/U)\cong V/W$ | $U$ phải nằm trong $W$ |
| Nếu không cái nào nằm trong cái nào? | $U/(U\cap W)\cong(U+W)/W$ | Khi ấy $U/W$ không có nghĩa |
| Viết tất cả trên một dòng ra sao? | $0\to W\to V\to V/W\to0$ là dãy khớp | Đường về từ $V/W$ đến $V$ là do ta chọn |

::: {.verse}
**Lời hẹn**

| Ba xô đứng dọc đường đèn,
| Trên mành một bóng nhìn quen mắt bà.
| Than thay mấy mẻ, vẫn ba,
| Bao nhiêu xẻng cứng, kim mà biết đâu.
| Thử quy tắc, hỏi một câu:
| Hai người một vệt, về đâu cuối cùng?
| Chung nan, quy tắc cứ dùng,
| Khác nan thì chớ ngại ngùng, bỏ đi.
:::

## Cánh cửa tiếp theo

Buổi chiều, trước khi đóng lò, bà Gessolk cho hai bạn ngó vào bên trong. Sau cửa lò là một cái sàng, một cái phễu và vô khối bồ hóng. Ở đây hai bạn thấy tận mắt than cứng với than mềm cùng rơi vào một cái phễu, và hiểu vì sao mặt số sau cửa lò không phân biệt nổi chúng. Nó chỉ đếm số xẻng. Sau bước $(1,-1)$, tức là thêm một xẻng than cứng và bớt một xẻng than mềm, kim của nó vẫn đứng ở chỗ cũ.

Rồi cửa lò sập lại, và làn hơi nước đầu tiên bay ra. Đứng bên ngoài thì chỉ còn các mặt số. Alice ghi lại xem với bước ấy mỗi mặt số chỉ gì, kể cả mặt số giờ đã khuất sau cửa lò.

| Mặt số | Nó chỉ gì | Với bước $(1,-1)$ nó chỉ |
|---|---|---:|
| Sau cửa lò | $x+y$ | $0$ |
| Sức nóng | $2x+2y$ | $0$ |
| Than cứng | $x$ | $1$ |

![Hình 4. Cái lò đã đóng và ba mặt số, mặt nào cũng được hỏi về bước (1, −1). Hai kim đứng yên.](figs/05-vi.svg)

Cô nhận ra cái bảng này đọc được theo hai cách. Ta có thể cầm một bước đi hỏi mọi mặt số. Nhưng ta cũng có thể cầm một mặt số mà hỏi xem nó không nhận ra những bước nào. Ở đây có hai mặt số bỏ sót đúng những bước như nhau, dù chúng hiện ra những con số khác nhau. Mà cái lò này chỉ là một cỗ máy nhỏ. Dưới sâu hơn còn những cỗ máy khác, mặt số nhiều đến mức cả tiếng đồng hồ đếm không xong, và đã bao năm chưa ai mở chúng ra.

"Một cỗ máy quên đi vài hướng," bà Gessolk nói vọng ra từ làn hơi nước. "Đứng bên ngoài, chỉ có mấy cái đồng hồ đo, làm sao hai cháu biết được hướng nào còn lại?"
