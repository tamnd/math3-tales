---
title: Khi một bài hát trở thành vector
form: 2
quote: "Đêm ấy hai bài hát gặp nhau ở cầu thang, bài nào cũng to hết cỡ. Tôi ngủ ngon chưa từng thấy."
by: "Em bé trên gác, nhiều năm về sau"
---

Bà Clara làm được đèn đủ mọi màu, chỉ trừ màu đen. Màu đen, bà bảo, là thứ ai cũng có sẵn trước khi bước vào đây.

Xưởng đèn nằm ở cuối ngõ. Trong xưởng có một bức tường trắng dài để thử đèn, và một chiếc máy mài ngân nga đúng một nốt trầm từ bữa sáng đến bữa tối. Giáo sư Abel bảo hai bạn nhỏ tới đây. Cô bé Alice kẹp dưới nách bản nhạc hôm trước, kèm theo câu hỏi còn bỏ dở: cộng một bài hát với một bài hát khác thì cộng thế nào? Bà Clara chưa cộng bài hát bao giờ. Nhưng bà cộng màu cả đời rồi, và theo bà thì cứ bắt đầu từ màu cũng được.

## Chiếc đèn chiếu ra bóng tối

Đèn của bà Clara có ba núm vặn: đỏ, lục và lam. Mỗi núm vặn được từ $0$ đến $255$, con số cho biết có bao nhiêu ánh sáng màu ấy phát ra. Thế thì mỗi chiếc đèn là một bộ ba con số. Khi hai đèn cùng chiếu vào một chỗ trên tường, lượng ánh sáng cộng lại theo từng màu:

$$(200;60;30)+(55;120;10)=(255;180;40)$$

Oliver có mang theo bản hiến pháp của các thế giới, và cậu dừng lại ở điều 5. Ai cũng có một vector đối. Thế thì phải có chiếc đèn $(-200;-60;-30)$, chiếc đèn chiếu ra bóng tối, và cậu muốn mua một chiếc. Cậu sẽ treo nó trên đầu giường, dành cho những buổi sáng mùa hè.

Bà Clara là người cẩn thận nên cũng đi tìm thử. Rồi bà bán cho cậu một món gần tốt bằng thế:

::: {.verse}
**Đặt mua bóng tối**

| Cậu vào hỏi một chiếc đèn
| Thắp lên tối mịt, tối đen cả nhà.
| Bà tìm khắp kệ gần xa
| Rồi đưa công tắc: đây mà, cháu ơi.
| Cậu đem bấm một cái thôi,
| Thì ra bóng tối khắp nơi vẫn chờ.
:::

Vậy những chiếc đèn không họp thành một thế giới. Đèn đã sáng thì không có đèn đối, vì chẳng núm nào vặn được xuống dưới $0$. Ngay điều 1 cũng không đúng. Hai chiếc đèn giống chiếc thứ nhất cùng chiếu thì được $(400;120;60)$, mà không một chiếc đèn nào tự mình làm được như thế, vì chẳng núm nào vặn được tới $400$.

Nhưng bản thân các bộ số thì chẳng có lỗi gì. Cứ bỏ hai cái chốt chặn ở hai đầu núm đi, cho cả ba con số được là số thực tùy ý, thì điều luật nào cũng đúng. Đó là thế giới $\mathbb R^3$. Cũng như vậy, các bộ gồm $n$ số họp thành thế giới $\mathbb R^n$. Đèn thật chỉ chiếm một chiếc hộp trong góc thế giới ấy, nhưng có cả thế giới vẫn hơn. Một bộ số có dấu trừ tuy không phải là đèn, song vẫn có ích, vì nó cho biết hai chiếc đèn chênh nhau bao nhiêu: bớt đỏ một chút, thêm lam một chút.

![Hình 1. Phần đỏ và phần lục của các đèn, không vẽ phần lam. Tổng của hai đèn vẫn nằm trong hộp. Gấp đôi đèn thứ nhất và vector đối là những mũi tên trong mặt phẳng, nhưng không phải là đèn.](figs/01-vi.svg)

## Bức tường gắn đèn

Trên tường, bà Clara gắn chín chiếc đèn trắng nhỏ thành ba hàng, mỗi hàng ba chiếc, và dùng chúng để viết. Mỗi hình trên tường là một bảng chín con số, mỗi đèn một số. Alice làm một nét đứng. Oliver làm một nét nằm, vì chiều hôm ấy trời cũng hơi buồn ngủ. Bà Clara bật cả hai hình cùng lúc, và mỗi chiếc đèn nhận tổng hai con số của mình.

![Hình 2. Hai hình và tổng của chúng. Con số trong ô cho biết đèn ấy sáng đến mức nào.](figs/02-vi.svg)

Hai nét chồng lên nhau thành dấu cộng, và chỗ sáng nhất là ở giữa, vì $3+2=5$. Các bảng cùng cỡ được cộng theo từng ô và nhân theo từng ô. Bảng có $m$ hàng và $n$ cột chẳng qua là một bộ $mn$ con số xếp thành nhiều hàng cho gọn, nên mười điều luật đúng vì cùng một lý do như trên. Thế giới này được viết là $\mathbb R^{m\times n}$. Hai bảng khác cỡ thì không có tổng, vì sẽ có những chiếc đèn không tìm được bạn. Chúng sống ở hai thế giới khác nhau.

Lấy một nửa hình này cộng với một nửa hình kia thì được một hình pha trộn, trong đó cả hai cùng hiện lên mờ mờ. Một tấm ảnh đen trắng có $100$ hàng và $100$ cột là một vector duy nhất, mang trong mình $10\,000$ con số.

## Tiếng máy mài

Giờ đến bài hát. Trong lúc bà Clara nói chuyện, máy mài vẫn ngân đều, mà tiếng ngân ấy là không khí đang rung. Áp suất không khí ở bên tai ta lúc cao hơn mức trung bình một chút, lúc thấp hơn một chút, rồi lại cao hơn. Ở mỗi thời điểm, đó là một con số, dương hoặc âm. Vậy một âm thanh là một **hàm số**: đưa vào thời điểm $t$ thì được con số $f(t)$.

Gọi $f$ là tiếng ngân của máy mài. Áp suất của nó lên xuống theo một đường sóng trơn, và mỗi lượt sóng kéo dài $8$ phần nghìn giây. Gọi $g$ là một âm thứ hai, chỉ mạnh bằng một nửa, và mỗi lượt sóng chỉ mất $4$ phần nghìn giây. (Đường sóng trơn như thế gọi là **đường hình sin**. Ở đây ta chỉ cần các độ cao của nó, ghi sẵn trong bảng. Số $1$ là áp suất cao nhất của $f$.) Khi cả hai cùng vang lên trong phòng, không khí phải rung theo cả hai cùng một lúc, và áp suất của chúng cộng lại.

| Thời điểm $t$, tính bằng phần nghìn giây | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Âm thứ nhất $f$ | 0 | 0,71 | 1 | 0,71 | 0 |
| Âm thứ hai $g$ | 0 | 0,5 | 0 | −0,5 | 0 |
| Cả hai cùng lúc | 0 | 1,21 | 1 | 0,21 | 0 |
| Âm đối của $f$ | 0 | −0,71 | −1 | −0,71 | 0 |

Câu hỏi trên bản nhạc đã có lời đáp. Hai bài hát được cộng theo từng thời điểm, và $(f+g)(t)=f(t)+g(t)$ nói đúng điều ấy. Nhân một bài hát với $3$ là nhân mọi con số của nó với $3$. Vẫn bài hát ấy, nhưng mạnh gấp ba, và nghe to hơn.

![Hình 3. Hai âm và tổng của chúng. Ở mỗi thời điểm, độ cao của đường thứ ba bằng tổng độ cao của hai đường phía trên.](figs/03-vi.svg)

Vector $\mathbf 0$ của thế giới này là hàm số bằng $0$ ở mọi thời điểm, tức là sự im lặng. Và điều mà không chiếc đèn nào làm được thì âm thanh lại làm được. Âm đối của $f$ xuống dưới mức trung bình đúng lúc $f$ lên trên, và $f+(-f)$ là im lặng. Oliver mê ngay chuyện này, và quả thật người ta đã lắp nó vào tai nghe. Một chiếc micrô nhỏ nghe tiếng ồn, còn loa phát ra âm đối. Có điều phải đối nhau ở từng thời điểm. Âm đối đến muộn một chút là các con số không triệt tiêu hết nữa, và tiếng ồn vẫn còn một phần. Đến muộn nhiều thì tiếng ồn còn mạnh thêm.

![Hình 4. Một âm, âm đối của nó, và những gì còn lại khi phát cả hai cùng lúc.](figs/04-vi.svg)

::: {.verse}
**Gặp nhau trên cầu thang**

| Một bài đi lên gác,
| Bài đối bước xuống thang.
| Bài này vừa đẩy tới,
| Bài kia kéo nhẹ nhàng.
|
| Gặp nhau ở chiếu nghỉ,
| Cả hai hát hết hơi.
| Trên gác, em bé ngủ
| Chẳng nghe thấy một lời.
:::

## Khe hở trên tờ giấy

Có chắc là cả mười điều luật đều đúng cho bài hát không? Một bài hát có vô số thời điểm, chẳng ai kiểm tra hết được. Alice lấy một tờ giấy, rạch một khe hẹp, rồi đặt tờ giấy lên hai đường cong. Bây giờ chỉ còn nhìn thấy một thời điểm, và ở thời điểm ấy mỗi đường cong chỉ là một con số. Với các con số thì luật đã biết rồi: $0{,}71+0{,}5$ cũng bằng $0{,}5+0{,}71$. Cô đẩy cái khe sang bên. Ở thời điểm tiếp theo có hai con số khác, và điều luật ấy vẫn đúng. Không thời điểm nào là ngoại lệ, nên $f+g=g+f$ đúng cho cả bài hát. Chín điều còn lại cũng được đọc qua khe như vậy.

![Hình 5. Qua khe chỉ thấy một thời điểm, và ở đó hai bài hát chỉ là hai con số.](figs/05-vi.svg)

Trong lập luận này, ta chẳng hề dùng đến chuyện $t$ là thời gian. Ta chỉ cần một điều: bài hát gán cho mỗi thời điểm một con số. Nhưng bộ số $(200;60;30)$ cũng thế, nó gán cho mỗi núm vặn một con số. Một hình trên tường gán cho mỗi chiếc đèn một con số. Một dãy số gán cho mỗi số $1,2,3,\dots$ một con số, kéo dài mãi. Vậy tất cả đều là hàm số, và khe giấy dùng được cho tất cả. Gọi $S$ là tập hợp các vị trí, vị trí gì cũng được, miễn là có ít nhất một. Những hàm số gán cho mỗi phần tử của $S$ một con số họp thành một thế giới, viết là $\mathcal F(S)$.

![Hình 6. Bộ có 4 số, bộ có 16 số, và một hàm số có giá trị ở mọi thời điểm.](figs/06-vi.svg)

## Trang đại số

Một đa thức như $1+2x+3x^2$ cũng là một hàm số. Con số đứng trước $1$, trước $x$ và trước $x^2$ gọi là **hệ số**, còn số mũ cao nhất có mặt gọi là **bậc**. Đa thức này có bậc $2$. Muốn cộng hai đa thức, không cần biết $x$ bằng bao nhiêu. Dù $x$ là số nào thì $2x$ với $1x$ cũng thành $3x$, vì điều 10 cho phép cộng $2$ với $1$ trước. Vậy chỉ cần làm việc với các hệ số.

| | $1$ | $x$ | $x^2$ |
|---|---:|---:|---:|
| $1+2x+3x^2$ | 1 | 2 | 3 |
| $4+x+2x^2$ | 4 | 1 | 2 |
| Tổng | 5 | 3 | 5 |
| Gấp đôi đa thức đầu | 2 | 4 | 6 |

Bảng này cộng theo ba núm vặn, chỉ khác là những núm này vặn bao nhiêu cũng được. Máy tính lưu một đa thức cũng theo cách ấy, thành một bộ hệ số. Tất cả các đa thức bậc không quá $2$ họp thành thế giới $\mathcal P_2$. Với bậc không quá $n$ thì ta có $\mathcal P_n$.

Oliver không ưa mấy chữ "không quá". Sao không lấy hẳn những đa thức có bậc đúng bằng $2$ cho rõ ràng? Cậu chọn hai đa thức như thế, $x+x^2$ và $1-x^2$, rồi đem cộng. Hai bình phương triệt tiêu nhau, trên giấy còn lại $1+x$, một đường thẳng. Vậy tập hợp này phạm điều 1. Tập hợp này cũng thiếu vector $\mathbf 0$, vì trong đa thức $0$ làm gì có $x^2$. Mấy chữ "không quá" để dành chỗ cho tất cả những gì có thể còn lại sau khi cộng.

![Hình 7. Hai đường cong bậc 2 có tổng là một đường thẳng.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Từ ba núm vặn đến mọi hàm số, chỉ một quy tắc: chỗ nào cộng theo chỗ nấy.](figs/08-vi.svg)

| Thế giới | Một vector | Cộng theo | Vector $\mathbf 0$ |
|---|---|---|---|
| $\mathbb R^n$ | $(200;60;30)$ | từng núm vặn | $(0;\dots;0)$ |
| $\mathbb R^{m\times n}$ | một hình trên tường | từng chiếc đèn | hình tối đen |
| $\mathcal F(S)$ | một bài hát | từng thời điểm | im lặng |
| $\mathcal P_n$ | $1+2x+3x^2$ | từng hệ số | đa thức $0$ |

Biết vậy để làm gì? Người chỉnh âm tăng đàn vĩ cầm lên mạnh gấp đôi, giảm trống còn một nửa rồi cộng cả hai lại, là đang làm phép tính với vector. Cuốn sách này chứng minh được điều gì về vector thì điều ấy cũng đúng cho những bài hát trên bàn chỉnh âm, cho ảnh chụp và cho đa thức. Không ai phải chứng minh lại cho từng thứ một.

Lúc hai bạn ra về, bà Clara đang sửa một cặp đèn cho bác thợ làm bánh. Một chiếc màu đỏ, một chiếc màu lục, và ai đó đã buộc hai núm vặn vào chung một cái que, nên hễ xoay là chúng xoay cùng nhau. Cặp đèn ấy vẫn sáng được từ tối hẳn đến hết cỡ, nhưng không còn pha được đủ mọi màu nữa. Alice đứng ở cửa ngoái lại nhìn. Giả sử hai núm kia không có chốt chặn. Những màu mà cái que tội nghiệp ấy cho phép có họp thành một thế giới riêng không?

## Bí mật toán học

> **Định nghĩa.** Với một tập hợp $S$ khác rỗng, $\mathcal F(S)$ là tập hợp tất cả các hàm số $f:S\to\mathbb R$, với $(f+g)(s)=f(s)+g(s)$ và $(af)(s)=a\,f(s)$ cho mọi $s\in S$ và $a\in\mathbb R$.
>
> **Định lý.** $\mathcal F(S)$ là một không gian vector thực. Vector $\mathbf 0$ của không gian ấy là hàm số bằng $0$ tại mọi $s\in S$, và vector đối của $f$ là hàm số nhận giá trị $-f(s)$.
>
> **Ví dụ.** Các bộ số $\mathbb R^n$, các bảng $\mathbb R^{m\times n}$ và các dãy số đều thuộc loại này, với $S$ là tập hợp các vị trí. Các đa thức $a_0+a_1x+\dots+a_nx^n$ có bậc không quá $n$, kể cả đa thức $0$, họp thành không gian vector $\mathcal P_n$. Các đa thức có bậc đúng bằng $n$ thì không họp thành không gian vector, với mọi $n$.

Cách đọc ký hiệu: $f:S\to\mathbb R$ nghĩa là $f$ nhận một phần tử của $S$ và trả lại một số thực. Những con số nhỏ trong $a_0,a_1,\dots$ chỉ để phân biệt các hệ số với nhau, nên $a_2$ là hệ số đứng trước $x^2$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\mathbb R^n$ | Núm vặn không có chốt chặn | Gói màu sắc, giá cả, vị trí vào một vector |
| $\mathbb R^{m\times n}$ | Hai nét chồng thành dấu cộng | Ảnh chụp và mọi loại bảng |
| $\mathcal F(S)$ | Hai đường cong, độ cao cộng với độ cao | Âm thanh và mọi thứ biến đổi theo thời gian |
| Vector $\mathbf 0$ và âm đối | Sự im lặng, và bài hát đi xuống khi bài kia đi lên | Khử tiếng ồn |
| Luật cho hàm số | Một khe giấy đẩy từ đầu đến cuối | Chứng minh một lượt cho vô số thời điểm |
| $\mathcal P_n$ | Ba núm vặn tên là $1$, $x$, $x^2$ | Làm việc với đa thức như với bộ số |

## Thử nghĩ xem

1. Trong $\mathcal P_2$, phải cộng thêm đa thức nào vào $2-x+3x^2$ để được vector $\mathbf 0$?
2. Xét tất cả các hàm số trên trục số có giá trị $0$ tại điểm $1$. Tổng của hai hàm số như thế có còn thuộc loại ấy không? Còn những hàm số có giá trị $1$ tại đó thì sao?
3. Oliver vặn âm đối to quá mức và phát $-2f$ cùng lúc với $f$. Ta nghe thấy gì?

::: {.answers}
**Lời giải.** 1. Vector đối $-2+x-3x^2$, vì các hệ số phải triệt tiêu từng cặp. 2. Với giá trị $0$ thì có, vì $0+0=0$. Với giá trị $1$ thì không, vì tổng có giá trị $1+1=2$ tại đó. 3. Tổng là $f+(-2f)=-f$. Đó là âm đối phát hết sức, nên căn phòng ồn y như lúc đầu.
:::

## Ghi chú lịch sử

**Người kỹ sư bán sự im lặng.** Tháng 1 năm 1933, Paul Lueg nộp đơn xin bằng sáng chế ở Đức cho một quy trình làm im tiếng động, và năm 1936 ông được cấp bằng ở Mỹ. Một chiếc micrô thu tiếng ồn, một chiếc loa phát lại tiếng ấy với pha ngược. Theo lời bằng sáng chế, hễ một lớp không khí nén tới micrô thì loa phát ra một lớp không khí loãng, và hai sóng âm sẽ "triệt tiêu nhau, hoặc làm nhau yếu đi". Viết thêm vế "hoặc" ấy, người xin bằng quả là thận trọng.

*Nguồn: P. Lueg, "Process of silencing sound oscillations", bằng sáng chế Hoa Kỳ số 2.043.416, ngày 9 tháng 6 năm 1936.*
