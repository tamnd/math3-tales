---
title: Mỗi ngày thêm một viên
form: 2
quote: "Đá thì chẳng bao giờ thừa. Tôi nói thế ở mọi cái sân tôi từng làm đốc công. Cả thảy mười một sân."
by: "Bác đốc công"
---

Tòa Thị chính thấy sổ sách của ông thợ lát đường sơ sài quá, bèn cử đến một bác đốc công. Bác là người cẩn thận. Bác vừa thắt lưng vừa đeo dây đeo quần, đi đâu cũng mang hai chiếc ô, phòng khi một chiếc đang mở, và bác đặt ra cho cái sân đúng một quy tắc. Sáng nào cũng phải chở đến số đá bằng số đang nằm trong sân, để đống đá gấp đôi. Rồi thêm một viên nữa phòng xa. Biết đâu lại có viên vỡ.

Ngày thứ nhất, trong sân có một viên. Ông thợ thấy thế là vừa đủ. Ngày thứ hai có ba viên, ngày thứ ba bảy viên, ngày thứ tư mười lăm viên. Cổng vẫn còn mở được dễ dàng.

Sân chứa được một nghìn viên. Ông thợ không nói gì nhiều, nhưng đến tối ông hỏi Alice và Oliver: đến ngày thứ mấy thì ông hết lối vào sân của chính mình?

![Hình 1. Đống đá trong bốn ngày đầu. Viên màu kem của ngày 1 có sẵn từ đầu. Viên đậm là đá có từ hôm trước, viên nhạt là đá mới chở đến, viên cam là viên phòng xa.](figs/01-vi.svg)

## Viên đá không chịu đi

Gọi $a_n$ là số viên đá vào ngày thứ $n$ thì quy tắc của bác đốc công là

$$a_n=2a_{n-1}+1,\qquad a_1=1.$$

Alice nhận ra dãy này. 1, 3, 7, 15, 31 là số lần chuyển của tòa tháp, và lần ấy họ đã có một mẹo: cộng thêm 1 thì mỗi lần gấp đúng hai. Nhưng tại sao lại là 1? Và nếu bác đốc công còn cẩn thận hơn, đòi phòng xa nhiều viên hơn nữa, thì làm thế nào?

Oliver thích mẹo của những viên đá sơn màu hơn. Cậu đoán một lũy thừa, $r^n=2r^{n-1}+1$, rồi đem chia. Ở hai phần đầu, chữ $n$ mất đi đúng như ý muốn, còn số 1 thì biến thành một phân số, mỗi chỗ một khác. Cậu bèn tạm bỏ số 1 ra. Khi ấy quy tắc là $a_n=2a_{n-1}$, và các lũy thừa của 2 thỏa mãn quy tắc ấy: 2, 4, 8. Nhưng với quy tắc thật thì số 4 lẽ ra phải là $2\cdot2+1$, tức là 5.

Chính số 1 làm hỏng điều cậu đoán. Vậy phải tìm một dãy sống chung được với số 1 ấy.

## Cái sân nợ một viên đá

Nếu quy tắc ngày nào cũng cộng thêm cùng một số thì biết đâu có một dãy mà ngày nào cũng là cùng một số. Đoán thế là khiêm tốn lắm rồi. Muốn có đống đá $c$ viên không bao giờ thay đổi thì phải có

$$c=2c+1.$$

Oliver giải ra $c=-1$. Cậu đặt phấn xuống. Sau vụ âm một lối đi, cậu không gạch chéo số nào nữa, chỉ thở dài.

Hãy tưởng tượng một cái sân đang nợ nhà bên một viên đá. Sáng ra món nợ gấp đôi, thành nợ hai viên. Rồi viên phòng xa được chở đến, sân đem trả ngay, và còn nợ một viên. Hôm sau lại đúng như thế. Đó là cái sân duy nhất mà bác đốc công có đặt đá đến bao giờ thì vẫn y nguyên.

![Hình 2. Cái sân nợ một viên đá. Gấp đôi thì thành hai món nợ, rồi viên thêm trả được một món.](figs/02-vi.svg)

::: {.verse}
**Cái sân mắc nợ**

| Sân tôi chẳng có viên nào,
| Lại còn nợ một, hỏi sao cho giàu.
| Gấp đôi, nợ cũng tăng mau,
| Sáng ra nợ một, lát sau hai viên.
| Viên thêm chở đến, trả liền,
| Vẫn còn nợ một, triền miên tháng ngày.
:::

## Hai cái sân có gì chung

Vậy là đã có một dãy theo đúng quy tắc, nhưng không phải dãy của sân ông thợ. Làm sao đi từ món nợ sang những viên đá?

May sao bác đốc công còn trông một cái sân thứ hai bên kia sông, cũng với quy tắc ấy. Ngày thứ nhất ở đó đã có bốn viên. Alice viết hai dãy, dãy nọ dưới dãy kia, rồi lấy dãy dưới trừ dãy trên.

| Ngày thứ | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Sân ông thợ | 1 | 3 | 7 | 15 | 31 |
| Sân bên kia sông | 4 | 9 | 19 | 39 | 79 |
| Hiệu | 3 | 6 | 12 | 24 | 48 |

Hiệu cứ gấp đôi, và không cộng thêm gì cả. Cứ xem ngày thứ hai: $9=2\cdot4+1$ và $3=2\cdot1+1$. Lấy dòng trước trừ dòng sau: $6=2\cdot3$. Dòng nào cũng có viên phòng xa, nên trừ đi thì viên ấy mất. Ngày nào cũng vậy, và với hai cái sân nào dưới tay bác đốc công cũng vậy.

![Hình 3. Hai cái sân trong bốn ngày đầu. Phần màu cam là hiệu. Phần ấy mỗi ngày gấp đôi, và bên trong không có viên phòng xa nào.](figs/03-vi.svg)

Thế thì với cái sân mắc nợ cũng vậy. Hãy so sân ông thợ với sân ấy. Hiệu $a_n-(-1)$ là một dãy theo **quy tắc trơn**, tức là quy tắc không cộng thêm gì. Đó chính là quy tắc thuần nhất của truyện 6.2, trơn hay thuần nhất cũng là một. Những dãy như thế ta đã biết: đó là $b\cdot2^n$. Vì vậy

$$a_n=b\cdot2^n-1.$$

Với quy tắc nào kiểu này cũng vậy. Chọn một dãy bất kỳ theo quy tắc đầy đủ. Đem cộng lần lượt với từng dãy trơn thì được mọi dãy theo quy tắc đầy đủ. Hệ số $b$ thì do ngày thứ nhất quyết định. Có 1 viên thì $2b-1=1$, nên $b=1$. Bên kia sông thì $2b-1=4$, nên $b=\frac52$.

$$2^n-1\qquad\text{và}\qquad\tfrac52\cdot2^n-1=5\cdot2^{n-1}-1$$

Số 1 của tòa tháp từ đó mà ra. Đấy là món nợ của cái sân không bao giờ thay đổi.

Oliver thì làm theo thứ tự khác. Cậu chọn ngay các lũy thừa của 2 sao cho bắt đầu bằng 1, tức là $2^{n-1}$, rồi mới viết thêm $-1$ vào sau. Thế là được 0, 1, 3, và ngày thứ nhất sân trống trơn. Hệ số phải chọn sau cùng, khi dãy đã đủ mặt.

Còn cái cổng? Ngày thứ 9 có $512-1=511$ viên, ngày thứ 10 có 1023 viên. Vậy sáng ngày thứ mười ông thợ sẽ phải trèo tường. Sân bên kia sông thì sớm hơn một ngày.

![Hình 4. Hai cái sân từ ngày thứ 6 đến ngày thứ 10. Nét đứt là mức một nghìn viên mà sân chứa được. Ngày thứ 10, sân ông thợ hơn mức ấy 23 viên. Bên kia sông hôm ấy có 2559 viên, tờ giấy không đủ cao để vẽ.](figs/04-vi.svg)

## Cẩn thận hơn nữa

Bác đốc công không lo cho cái cổng mà lo cho viên đá phòng xa. Càng làm lâu thì càng dễ vỡ nhiều. Sang tháng sau, sân sẽ bắt đầu lại từ một viên, và ngày thứ $n$ phải thêm $n$ viên: ngày thứ hai thêm hai viên, ngày thứ ba thêm ba viên:

$$a_n=2a_{n-1}+n.$$

Ta được 1, 4, 11, 26. Giờ thì không số cố định nào làm nghiệm được. Phần thêm 2, 3, 4 nằm trên một đường thẳng, nên Alice đoán một đường thẳng, $c\,n+d$. Vào ngày hôm trước, đường thẳng ấy cho $c(n-1)+d$. Đặt cả hai vào quy tắc:

$$\begin{aligned}c\,n+d&=2\bigl(c(n-1)+d\bigr)+n\\&=2c\,n-2c+2d+n\\&=(2c+1)\,n+(2d-2c)\end{aligned}$$

Hai vế phải bằng nhau vào mọi ngày. Cứ sang ngày hôm sau thì vế trái tăng thêm $c$, còn dòng cuối tăng thêm $2c+1$. Muốn bằng nhau mãi thì hai bên phải tăng như nhau. Vậy $c=2c+1$, lại được $c=-1$. Khi ấy phần còn lại cũng phải bằng nhau: $d=2d-2c$, nên $d=2c=-2$. Đường thẳng là $-n-2$, tức là $-3,-4,-5$, và thử lại thì $2\cdot(-3)+2=-4$. Với ngày thứ nhất, $2b-3=1$ nên $b=2$, và cả dãy là

$$a_n=2^{n+1}-n-2.$$

Vậy ta đoán theo hình dạng của phần thêm: thêm số cố định thì đoán số cố định, thêm theo đường thẳng thì đoán đường thẳng. Phần thêm là $3^n$ thì đoán $c\cdot3^n$. Cách này dùng được, miễn là quy tắc trơn chưa có sẵn hình dạng ấy.

## Khi hình dạng đã có chủ

Với những vạch phấn qua sân, họ có quy tắc $L_n=L_{n-1}+n$. Phần thêm ở đó cũng là đường thẳng, và Oliver lại đoán $c\,n+d$:

$$c\,n+d=c(n-1)+d+n.$$

Bớt $c\,n+d$ ở cả hai vế thì còn $0=-c+n$, tức là $c=n$. Nhưng $c$ phải là một số cố định, mà $n$ thì mỗi chỗ một khác. Đoán thế là hỏng, và số $d$ cũng mất hẳn. Chuyện này có lý do. Số cố định nào cũng theo quy tắc trơn $L_n=L_{n-1}$, nên $d$ chẳng bù được cho phần thêm nào. Hình dạng của các số cố định đã có chủ.

Chuyện này họ đã gặp, hồi có hai chiếc chìa khóa, và lần ấy chữ $n$ đã giúp được. Oliver bèn nhân điều mình đoán với $n$ và thử $c\,n^2+d\,n$. Giờ thì không phần nào đứng yên nữa. Đi từ chỗ thứ $n-1$ sang chỗ thứ $n$, phần $d\,n$ tăng thêm $d$. Phần $c\,n^2$ tăng thêm $c\,(2n-1)$, vì $n^2-(n-1)^2=2n-1$. Cộng lại phải bằng phần thêm $n$:

$$\begin{aligned}c\,(2n-1)+d&=n\\2c\,n+(d-c)&=n\end{aligned}$$

Vậy $2c=1$ và $d-c=0$, nên cả hai số đều bằng $\frac12$. Dãy $\frac12n^2+\frac12n$ theo đúng quy tắc. Các dãy trơn là các số cố định, và $L_0=1$ cho biết phải cộng thêm 1:

$$L_n=1+\frac{n(n+1)}2.$$

Hình 5 cho thấy điều ấy mà không cần đoán. Lúc đầu cả sân là một mảnh, rồi các vạch thêm 1, 2, 3 và 4 mảnh. Tổng ấy là một cầu thang, bằng một nửa hình chữ nhật có 20 ô. Vậy bốn vạch cho $1+10=11$ mảnh.

![Hình 5. Các số từ 1 đến 4 xếp thành cầu thang, hai lần. Hai cầu thang ghép thành hình chữ nhật 4 nhân 5, nên mỗi cầu thang là một nửa.](figs/05-vi.svg)

Với lũy thừa cũng vậy. Ở truyện 6.3 về hai chiếc chìa khóa, quy tắc cho số viên đá là $s_n=2s_{n-1}+2^{n-2}$. Đoán $c\cdot2^n$ rồi chia cho $2^{n-2}$ thì được $4c=4c+1$, chẳng số nào làm cho đúng. Các lũy thừa của 2 theo quy tắc trơn, nên hình dạng này cũng có chủ rồi. Đoán $c\,n\,2^n$ rồi đem chia thì được

$$4c\,n=4c\,(n-1)+1.$$

Vậy $4c=1$, và $c=\frac14$ thì vừa. Đó chính là một phần tư ở truyện 6.3.

| Quy tắc | Đoán lần đầu | Hình dạng đã có chủ chưa? | Một dãy theo đúng |
|---|---|---|---|
| $a_n=2a_{n-1}+1$ | $c$ | chưa | $-1$ |
| $a_n=2a_{n-1}+n$ | $c\,n+d$ | chưa | $-n-2$ |
| $a_n=2a_{n-1}+3^n$ | $c\cdot3^n$ | chưa | $3\cdot3^n$ |
| $L_n=L_{n-1}+n$, vạch phấn ở truyện 6.1 | $c\,n+d$ | rồi, là các số cố định | $\frac12n^2+\frac12n$ |
| $s_n=2s_{n-1}+2^{n-2}$, số viên đá ở truyện 6.3 | $c\cdot2^n$ | rồi, là các lũy thừa của 2 | $\frac14\,n\,2^n$ |

## Con đường đã đi

![Hình 6. Từ một viên đá phòng xa đến mọi phần thêm.](figs/06-vi.svg)

::: {.verse}
**Theo đúng thứ tự**

| Phần thêm hình dạng ra sao,
| Đoán theo hình ấy, đặt vào thử xem.
| Nếu hình có chủ, thì đem
| Nhân $n$ vào đó, thử thêm lần này.
| Dãy trơn cộng tiếp vào đây,
| Số nhân thì chọn theo ngày đầu tiên.
:::

Tối ngày thứ chín, ông thợ đóng đinh kín cổng từ bên trong, còn bác đốc công thì ở bên ngoài, và sân được yên. Dưới một viên đá, ông tìm thấy lá thư cũ của Tòa Thị chính. Lá thư vẫn hỏi về những lối đi thường của ông, không sơn màu, không đốc công, không thêm gì cả. Đáng lẽ phải dễ nhất mới đúng. Nhưng Oliver đã thử rồi, và trong các số nguyên cậu chẳng tìm được nghiệm nào. Khi ấy thì mẹo kia làm được gì?

## Bí mật toán học

> Hệ thức truy hồi có thêm phần $f(n)$, chẳng hạn $a_n=p\,a_{n-1}+q\,a_{n-2}+f(n)$, được gọi là **không thuần nhất**. Bỏ $f(n)$ đi thì được hệ thức thuần nhất tương ứng, tức là quy tắc trơn.
>
> Hiệu của hai dãy theo quy tắc đầy đủ là một dãy theo quy tắc thuần nhất. Vì thế
>
> $$\text{mọi dãy}=\text{một nghiệm riêng}+\text{mọi dãy thuần nhất}.$$
>
> **Nghiệm riêng** là một dãy bất kỳ theo quy tắc đầy đủ. Hãy đoán theo hình dạng của phần thêm: số cố định, đường thẳng, lũy thừa. Nếu đã có dãy mang hình dạng ấy theo quy tắc thuần nhất thì nhân điều mình đoán với $n$. Các số đầu của dãy thì để sau cùng hãy tính.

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

**Mười hai lần gấp.** Mỗi lần gấp một tờ giấy, số lớp lại gấp đôi. Người ta từng hay nói rằng không ai gấp nổi một tờ giấy quá tám lần. Cô nữ sinh người Mỹ Britney Gallivan không tin. Cô tính xem mỗi lần gấp thêm thì tốn bao nhiêu chiều dài, vì giấy phải vòng qua tất cả những lớp đã có. Tháng 12 năm 2001 cô tìm ra công thức. Trước hết cô gấp một lá vàng mỏng được mười hai lần, rồi tháng 1 năm 2002 cô gấp một dải giấy dài, cũng được mười hai lần. Sau mười hai lần thì có 4096 lớp. Theo công thức của cô, muốn gấp một dải giấy $n$ lần theo cùng một chiều thì dải ấy phải dài ít nhất $\frac{\pi d}6\,(2^n+4)(2^n-1)$, trong đó $d$ là độ dày của giấy. Nhân hai ngoặc ra, ta gặp $4^n+3\cdot2^n-4$: hai lũy thừa với hệ số cố định, và một số cố định.

*Nguồn: E. W. Weisstein, "Folding", MathWorld.*
