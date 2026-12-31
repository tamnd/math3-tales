---
title: Mỗi ngày thêm một viên
form: 2
quote: "Đá thì chẳng bao giờ thừa. Tôi nói thế ở mọi cái sân tôi từng làm đốc công. Cả thảy mười một sân."
by: "Bác đốc công"
---

Tòa Thị chính thấy sổ sách của ông thợ lát đường sơ sài quá, bèn cử đến một bác đốc công. Bác là người cẩn thận. Bác vừa thắt lưng vừa đeo dây quai quần, đi đâu cũng mang hai chiếc ô, và bác đặt ra cho cái sân đúng một quy tắc. Sáng nào cũng phải chở đến số đá bằng số đang nằm trong sân, để đống đá gấp đôi. Rồi thêm một viên nữa phòng xa. Biết đâu lại có viên vỡ.

Ngày thứ nhất, trong sân có một viên. Ông thợ thấy thế là vừa đủ. Ngày thứ hai có ba viên, ngày thứ ba bảy viên, ngày thứ tư mười lăm viên. Cổng vẫn còn mở được dễ dàng.

Sân chứa được một nghìn viên. Ông thợ không nói gì nhiều, nhưng đến tối ông hỏi Alice và Oliver: đến ngày thứ mấy thì ông hết lối vào sân của chính mình?

![Hình 1. Đống đá trong bốn ngày đầu. Viên đậm là đá có từ hôm trước, viên nhạt là đá mới chở đến, viên cam là viên phòng xa.](figs/01-vi.svg)

## Viên đá không chịu đi

Gọi $a_n$ là số viên đá vào ngày thứ $n$ thì quy tắc của bác đốc công là

$$a_n=2a_{n-1}+1,\qquad a_1=1.$$

Alice nhận ra dãy này. 1, 3, 7, 15, 31 là số lần chuyển của tòa tháp, và lần ấy họ đã có một mẹo: cộng thêm 1 thì mỗi lần gấp đúng hai. Nhưng tại sao lại là 1? Và nếu bác đốc công còn cẩn thận hơn, đòi thêm phòng xa một số khác, thì làm thế nào?

Oliver thích mẹo của những viên đá sơn màu hơn. Cậu đoán một lũy thừa, $r^n=2r^{n-1}+1$, rồi đem chia. Hai phần đầu ngoan ngoãn nhỏ lại, còn số 1 thì biến thành một phân số, mỗi chỗ một khác. Cậu bèn tạm bỏ số 1 ra. Khi ấy quy tắc là $a_n=2a_{n-1}$, và các lũy thừa của 2 theo đúng: 2, 4, 8. Nhưng với quy tắc thật thì số 4 lẽ ra phải là $2\cdot2+1$, tức là 5.

Chính số 1 làm hỏng hết. Vậy thì phải hỏi xem số 1 ấy muốn gì.

## Cái sân nợ một viên đá

Nếu quy tắc ngày nào cũng cộng thêm cùng một số thì biết đâu có một dãy mà ngày nào cũng là cùng một số. Đoán như thế cũng chẳng có gì to tát. Muốn có đống đá $c$ viên không bao giờ thay đổi thì phải có

$$c=2c+1.$$

Oliver giải ra $c=-1$. Cậu đặt phấn xuống. Sau vụ âm một lối đi, cậu không gạch chéo số nào nữa, chỉ thở dài.

Hãy tưởng tượng một cái sân đang nợ nhà bên một viên đá. Sáng ra món nợ gấp đôi, thành nợ hai viên. Rồi viên phòng xa được chở đến, sân đem trả ngay, và còn nợ một viên. Hôm sau lại đúng như thế. Đó là cái sân duy nhất mà bác đốc công cứ việc đặt đá bao lâu tùy thích, chẳng có gì thay đổi.

![Hình 2. Cái sân nợ một viên đá. Gấp đôi thì thành hai món nợ, rồi viên thêm trả được một món.](figs/02-vi.svg)

::: {.verse}
**Cái sân mắc nợ**

| Sân tôi chẳng có viên nào,
| Lại còn nợ một, hỏi sao cho giàu.
| Gấp đôi, nợ cũng tăng mau,
| Sáng ra nợ một, lát sau hai hòn.
| Trả đi một, vẫn nợ còn,
| Ngày mai lại thế, nợ tròn một viên.
:::

## Hai cái sân có gì chung

Vậy là đã có một dãy theo đúng quy tắc, nhưng không phải dãy của sân ông thợ. Làm sao đi từ món nợ sang những viên đá?

May sao bác đốc công còn trông một cái sân thứ hai bên kia sông, cũng với quy tắc ấy. Ngày thứ nhất ở đó đã có bốn viên. Alice viết hai dãy, dãy nọ dưới dãy kia, rồi lấy dãy dưới trừ dãy trên.

| Ngày thứ | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Sân ông thợ | 1 | 3 | 7 | 15 | 31 |
| Sân bên kia sông | 4 | 9 | 19 | 39 | 79 |
| Hiệu | 3 | 6 | 12 | 24 | 48 |

Hiệu cứ gấp đôi, và không cộng thêm gì cả. Vì ngày thứ hai có $9=2\cdot4+1$ và $3=2\cdot1+1$. Lấy dòng trước trừ dòng sau: $6=2\cdot3$. Dòng nào cũng có viên phòng xa, nên trừ đi thì viên ấy mất. Ngày nào cũng vậy, và với hai cái sân nào dưới tay bác đốc công cũng vậy.

![Hình 3. Hai cái sân trong bốn ngày đầu. Phần màu cam là hiệu. Phần ấy mỗi ngày gấp đôi, và bên trong không có viên phòng xa nào.](figs/03-vi.svg)

Thế thì với cái sân mắc nợ cũng vậy. Hãy so sân ông thợ với sân ấy. Hiệu $a_n-(-1)$ là một dãy theo quy tắc trơn, tức là quy tắc không cộng thêm gì. Những dãy như thế ta đã biết: đó là $b\cdot2^n$. Vì vậy

$$a_n=b\cdot2^n-1.$$

Một dãy theo quy tắc đầy đủ, dãy nào cũng được, cộng với mọi dãy theo quy tắc trơn: gộp lại là có tất cả. Số phần $b$ thì do ngày thứ nhất quyết định. Có 1 viên thì $2b-1=1$, nên $b=1$. Bên kia sông thì $2b-1=4$, nên $b=\frac52$.

$$2^n-1\qquad\text{và}\qquad\tfrac52\cdot2^n-1=5\cdot2^{n-1}-1$$

Số 1 của tòa tháp từ đó mà ra. Đấy là món nợ của cái sân không bao giờ thay đổi.

Oliver thì làm nhanh hơn, và làm sai. Cậu chọn ngay các lũy thừa của 2 sao cho bắt đầu bằng 1, tức là $2^{n-1}$, rồi mới viết thêm $-1$ vào sau. Thế là được 0, 1, 3, và ngày thứ nhất sân trống trơn. Số phần phải chọn sau cùng, khi dãy đã đủ mặt.

Còn cái cổng? Ngày thứ 9 có $512-1=511$ viên, ngày thứ 10 có 1023 viên. Vậy sáng ngày thứ mười ông thợ sẽ phải trèo tường. Sân bên kia sông thì sớm hơn một ngày.

![Hình 4. Hai cái sân từ ngày thứ 6 đến ngày thứ 10. Nét đứt là mức một nghìn viên mà sân chứa được. Ngày thứ 10 bên kia sông có 2559 viên, tờ giấy không đủ cao để vẽ.](figs/04-vi.svg)

## Cẩn thận hơn nữa

Bác đốc công nghe chuyện, và bác không lo cho cái cổng mà lo cho viên đá phòng xa. Càng làm lâu thì càng dễ vỡ nhiều. Từ nay, ngày thứ $n$ phải thêm $n$ viên: ngày thứ hai thêm hai viên, ngày thứ ba thêm ba viên:

$$a_n=2a_{n-1}+n,$$

tức là 1, 4, 11, 26. Giờ thì không số cố định nào làm nghiệm được. Phần thêm 2, 3, 4 nằm trên một đường thẳng, nên Alice đoán một đường thẳng, $c\,n+d$. Đặt vào quy tắc thì được

$$c\,n+d=2\bigl(c(n-1)+d\bigr)+n=(2c+1)\,n+(2d-2c).$$

Điều này phải đúng với mọi $n$. Vậy số đứng trước $n$ ở hai vế phải bằng nhau, $c=2c+1$, lại được $c=-1$. Phần còn lại cũng phải bằng nhau, $d=2d-2c$, nên $d=2c=-2$. Đường thẳng là $-n-2$, tức là $-3,-4,-5$, và thử lại thì $2\cdot(-3)+2=-4$. Với ngày thứ nhất, $2b-3=1$ nên $b=2$, và cả dãy là

$$a_n=2^{n+1}-n-2.$$

Vậy ta đoán theo hình dạng của phần thêm. Thêm số cố định thì đoán số cố định, thêm theo đường thẳng thì đoán đường thẳng, thêm lũy thừa thì đoán đúng lũy thừa ấy.

Nhỡ đoán hỏng thì sao? Với những vạch phấn qua sân, họ có quy tắc $L_n=L_{n-1}+n$. Phần thêm ở đó cũng là đường thẳng. Nhưng $c\,n+d=c(n-1)+d+n$ rút lại thành $c=n$, mà thế thì $c$ đâu còn cố định. Số $d$ thì mất hẳn. Cũng phải thôi: số cố định nào cũng theo quy tắc trơn $L_n=L_{n-1}$, nên $d$ đã có việc rồi, chẳng giúp gì được cho phần thêm. Chuyện này họ đã gặp, hồi có hai chiếc chìa khóa. Hình dạng nào đã có chủ thì nhân thêm với $n$. Đoán $c\,n^2+d\,n$ thì được, với $c=d=\frac12$, vậy sân có $L_n=1+\frac{n(n+1)}2$ mảnh.

![Hình 5. Các số từ 1 đến 4 xếp thành cầu thang, hai lần. Hai cầu thang ghép thành hình chữ nhật 4 nhân 5, nên mỗi cầu thang là một nửa.](figs/05-vi.svg)

| Quy tắc | Đoán lần đầu | Hình dạng đã có chủ chưa? | Một dãy theo đúng |
|---|---|---|---|
| $a_n=2a_{n-1}+1$ | $c$ | chưa | $-1$ |
| $a_n=2a_{n-1}+n$ | $c\,n+d$ | chưa | $-n-2$ |
| $a_n=2a_{n-1}+3^n$ | $c\cdot3^n$ | chưa | $3\cdot3^n$ |
| $L_n=L_{n-1}+n$ | $c\,n+d$ | rồi, là các số cố định | $\frac12n^2+\frac12n$ |
| $s_n=2s_{n-1}+2^{n-2}$, số viên đá ở truyện 6.3 | $c\cdot2^n$ | rồi, là các lũy thừa của 2 | $\frac14\,n\,2^n$ |

## Con đường đã đi

![Hình 6. Từ một viên đá phòng xa đến mọi phần thêm.](figs/06-vi.svg)

::: {.verse}
**Theo đúng thứ tự**

| Phần thêm hình dạng ra sao,
| Đoán theo hình ấy, đặt vào thử xem.
| Nếu hình có chủ, thì đem
| Nhân cùng số chỗ, đoán thêm lần này.
| Dãy trơn cộng tiếp vào đây,
| Số phần, chọn đúng theo ngày đầu tiên.
:::

Tối ngày thứ chín, ông thợ đóng đinh kín cổng từ bên trong, còn bác đốc công thì ở bên ngoài, và sân được yên. Dưới một viên đá, ông tìm thấy lá thư cũ của Tòa Thị chính. Lá thư vẫn hỏi về những lối đi thường của ông, không sơn màu, không đốc công, không thêm gì cả. Đáng lẽ phải dễ nhất mới đúng. Nhưng Oliver đã thử rồi, và trong các số nguyên cậu chẳng tìm được nghiệm nào. Khi ấy thì mẹo kia làm được gì?

## Bí mật toán học

> Hệ thức truy hồi có thêm phần $f(n)$, chẳng hạn $a_n=p\,a_{n-1}+q\,a_{n-2}+f(n)$, được gọi là **không thuần nhất**. Bỏ $f(n)$ đi thì được hệ thức thuần nhất tương ứng.
>
> Hiệu của hai dãy theo quy tắc đầy đủ là một dãy theo quy tắc thuần nhất. Vì thế
>
> $$\text{mọi dãy}=\text{một dãy theo đúng}+\text{mọi dãy thuần nhất}.$$
>
> Dãy đứng riêng ấy gọi là một **nghiệm riêng**. Hãy đoán theo hình dạng của phần thêm: số cố định, đường thẳng, lũy thừa. Nếu hình dạng ấy, hay một phần của hình dạng ấy, đã theo quy tắc thuần nhất thì nhân điều mình đoán với $n$. Các số đầu của dãy để đến sau cùng.

Ký hiệu $f(n)$ nghĩa là "phần thêm ở chỗ thứ $n$", chứ không phải $f$ nhân với $n$. Nếu hình dạng ấy ứng với một nghiệm kép của quy tắc thuần nhất thì phải nhân với $n$ hai lần. Điều này ta tạm tin.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Dãy đứng yên | Cái sân nợ một viên đá | Một nghiệm khi phần thêm cố định |
| Hiệu của hai dãy | Hai cái sân, một đốc công | Làm cho phần thêm mất đi |
| Một dãy cộng các dãy trơn | Món nợ, và những đống đá gấp đôi | Có mọi nghiệm cùng lúc |
| Hình dạng của phần thêm | Thêm đường thẳng, đoán đường thẳng | Đoán có phương hướng |
| Số đầu để sau cùng | Ngày thứ nhất mà sân trống trơn | Để mở đầu cho đúng |

## Thử nghĩ xem

1. Hãy tìm công thức cho $a_n=3a_{n-1}+2$ với $a_1=1$.
2. Hãy tìm công thức cho $a_n=3a_{n-1}+2^n$ với $a_1=2$. Đoán thế nào cho hợp với phần thêm?
3. Có bác đốc công mỗi ngày đặt đúng một viên đá và không gấp đôi gì cả: $a_n=a_{n-1}+1$. Ở đây có cái sân nào không bao giờ thay đổi không? Phải đoán gì thay vào?

::: {.answers}
**Lời giải.** 1. Từ $c=3c+2$ ta được $c=-1$. Vậy $a_n=3^nb-1$, và $3b-1=1$ cho $b=\frac23$. Công thức là $a_n=2\cdot3^{n-1}-1$, tức là 1, 5, 17. 2. Phần thêm là lũy thừa của 2, mà 2 không phải nghiệm của quy tắc thuần nhất, nên đoán $c\cdot2^n$. Chia $c\cdot2^n=3c\cdot2^{n-1}+2^n$ cho $2^{n-1}$ thì được $2c=3c+2$, vậy $c=-2$. Số đầu cho $3b-4=2$, $b=2$, và $a_n=2\cdot3^n-2^{n+1}$, tức là 2, 10, 38. 3. Không có, vì chẳng số nào làm cho $c=c+1$ đúng: mỗi ngày thêm một viên thì lúc nào cũng thay đổi. Số cố định nào cũng theo quy tắc thuần nhất $a_n=a_{n-1}$, nên hình dạng ấy đã có chủ. Đoán $c\,n$ thì được $c=1$, và mọi dãy đều có dạng $n+d$.
:::

## Ghi chú lịch sử

**Mười hai lần gấp.** Mỗi lần gấp một tờ giấy, số lớp lại gấp đôi. Người ta từng hay nói rằng không ai gấp nổi một tờ giấy quá tám lần. Cô nữ sinh người Mỹ Britney Gallivan không tin. Cô tính xem mỗi lần gấp thêm thì tốn bao nhiêu chiều dài, vì giấy phải vòng qua tất cả những lớp đã có. Tháng 12 năm 2001 cô tìm ra công thức. Trước hết cô gấp một lá vàng mỏng được mười hai lần, rồi tháng 1 năm 2002 cô gấp một dải giấy dài, cũng được mười hai lần. Sau mười hai lần thì có 4096 lớp.

*Nguồn: E. W. Weisstein, "Folding", MathWorld.*
