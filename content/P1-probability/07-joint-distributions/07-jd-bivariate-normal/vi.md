---
title: Cha cao, con bớt cao
form: 2
quote: "Lúc đo ai cũng đứng thẳng lắm. Khi đi ra, người nào cũng thấp đi một chút."
by: "Cái khung cửa có những vạch bút chì"
---

"Một trăm tám mươi chín," bác thợ diều nói rồi vạch bút chì lên khung cửa. Người đứng đó là một ông đầu bếp trên tàu, và con diều không phải cho ông. Con trai ông đang đi biển, thứ hai mới về. Đến hôm ấy phải có một con diều treo sẵn cho anh, cao đúng bằng anh, vì diều bác làm cho khách bao giờ cũng thế. Anh cao bao nhiêu thì người cha không nói được. "Cao," ông bảo, và giơ tay lên đâu đó trong không khí.

Cái nan phải cắt ngay hôm nay. "189," cậu Oliver nói. "Cha cao thì con cao." Cậu cược một tuần rửa bát.

Nếu là bạn, bạn sẽ cắt bao nhiêu?

![Hình 1. Người cha cao 189 xentimét. Con diều cho người con cao bao nhiêu thì còn chưa biết.](figs/01-vi.svg)

## Một nghìn cặp

Một trường hợp thì chưa chứng minh được gì, nên trước hết họ thỏa thuận lấy gì làm căn cứ. Trong ngăn kéo có danh sách một nghìn cặp, mỗi cặp là một người cha và con trai đã lớn, đến đo trong bốn mươi năm qua. Họ sẽ tìm những người cha cao cỡ ông đầu bếp, và chiều cao trung bình của các con trai họ sẽ quyết định ai thắng cược.

Gọi chiều cao của cha là $X$ và chiều cao của con là $Y$, tính bằng xentimét. Mỗi cặp là một điểm. Trong danh sách này cả hai chiều cao có trung bình 175 và độ lệch chuẩn 7, còn hệ số tương quan, con số ở câu chuyện thứ năm cho biết hai thứ cùng lên cùng xuống đến mức nào, là $\rho=0{,}5$. (Danh sách được làm ra cho câu chuyện này.) Các điểm làm thành một đám mây giống quả trứng nằm nghiêng.

| Cha cao từ ... đến | Số cặp | Chiều cao trung bình của các con |
|---|---:|---:|
| 159 đến 163 | 33 | 168,0 |
| 166 đến 170 | 138 | 171,8 |
| 173 đến 177 | 243 | 174,7 |
| 180 đến 184 | 142 | 178,2 |
| 187 đến 191 | 34 | 182,1 |

Oliver đọc hàng cuối hai lần rồi đi tìm cái tạp dề.

Những người cha ở hàng cuối cao hơn trung bình khoảng 14 xentimét, các con họ chỉ hơn khoảng 7. Ở hàng đầu, cha thấp hơn 14, con thấp hơn 7. Con của những người cha cao thì cao, nhưng tính chung thì chỉ hơn trung bình một nửa so với cha. Vậy với con trai ông đầu bếp, nên đoán chừng 182.

Đường thẳng tốt nhất qua đám mây này đi qua điểm của hai trung bình, và cứ thêm một xentimét của cha thì nó lên nửa xentimét. Nó có tên là **đường hồi quy**. "Hồi quy" nghĩa là quay về, ở đây là quay về phía trung bình.

![Hình 2. Một nghìn cặp. Trong dải những người cha từ 187 đến 191, chiều cao trung bình của những người con nằm trên đường thấp hơn.](figs/02-vi.svg)

## Sao không đi dọc quả trứng?

Oliver không đoán mò. Đường của cậu, con cao bằng cha, là trục dài của quả trứng, và trông nó mới là đường đúng. Nhưng câu hỏi về ông đầu bếp hỏi đến một dải thẳng đứng của đám mây. Trong dải quanh 189, có 31 trong 34 điểm nằm dưới đường của Oliver. Mỗi dải thẳng đứng cắt quả trứng thành một đoạn, và chiều cao trung bình của những người con nằm ở giữa đoạn ấy. Càng sang phải, đoạn càng ngắn. Đoạn cuối cùng chỉ còn là một điểm, nơi mép quả trứng dựng đứng, nên đường tốt nhất phải đi qua điểm đó.

Cũng có thể tính ra điều ấy. Hãy đo cả hai chiều cao từ trung bình, lấy độ lệch chuẩn làm đơn vị: ông đầu bếp có $x=2$. Khi đó $X$ và $Y$ có trung bình 0 và phương sai 1, còn hiệp phương sai là $\rho$. Bây giờ so sánh mọi quy tắc thuộc loại này: lấy con số của cha nhân với $t$ mà đoán. Quy tắc của Oliver là $t=1$, còn ai không hỏi gì đến người cha thì có $t=0$. Sai số bình phương trung bình, tính như ở câu chuyện thứ năm, là

$$\begin{aligned}E[(tX-Y)^2]&=t^2-2\rho t+1\\&=(t-\rho)^2+1-\rho^2.\end{aligned}$$

Bình phương không bao giờ âm. Vậy sai số nhỏ nhất khi $t=\rho$, và để tìm nó chỉ cần biết hệ số tương quan. Đám mây không nhất thiết phải giống quả trứng. Nhân với 49 thì ra xentimét vuông:

| Quy tắc | Cho con ông đầu bếp | Sai số bình phương trung bình | Căn bậc hai |
|---|---:|---:|---:|
| cao bằng cha | 189 | 49 | 7,0 cm |
| luôn luôn 175 | 175 | 49 | 7,0 cm |
| cách 175 một nửa | 182 | 36,75 | 6,1 cm |

Trên danh sách này, quy tắc của Oliver không hơn gì việc chẳng hỏi đến người cha.

![Hình 3. Sai số bình phương trung bình với mỗi hệ số góc t, lấy phương sai làm đơn vị. Nó nhỏ nhất ở 0,5.](figs/03-vi.svg)

## Quả trứng từ đâu ra

"Vậy người con nhận một nửa từ cha ạ?" cô bé Alice hỏi. Danh sách không nói được con người lớn lên thế nào. Nhưng có một công thức cho ra những danh sách như thế, dù nguyên nhân thật là gì đi nữa. Lấy hai biến chuẩn tắc độc lập $Z_1$ và $Z_2$. Ở cột của cha ta ghi $X=Z_1$, còn ở cột của con thì ghi

$$Y=\rho\,Z_1+\sqrt{1-\rho^2}\,Z_2.$$

Phần đầu lấy từ con số của cha, phần sau là mới. Phương sai là $\rho^2+(1-\rho^2)=1$, nên chiều cao của những người con cũng tản rộng như của những người cha. Với ông đầu bếp ta được $1+0{,}87\,Z_2$: tính ra xentimét là một ngọn đồi quanh 182 với độ lệch chuẩn $6{,}1$.

Bây giờ đến lượt hệ số diện tích của câu chuyện trước. Viết $s$ thay cho $\sqrt{1-\rho^2}$. Công thức đưa $(z_1;\ z_2)$ thành $x=z_1$, $y=\rho z_1+sz_2$. Trong mỗi dải thẳng đứng, nó ép các độ cao lại còn $s$ lần, rồi dời cả dải lên hay xuống, và việc dời ấy không làm diện tích thay đổi. Vậy mọi diện tích đều được nhân với $s$, và độ dày phải chia cho $s$. (Ma trận của bước này có định thức $s$.) Đám mây tròn có độ dày $\frac1{2\pi}e^{-(z_1^2+z_2^2)/2}$. Với $z_2=\frac{y-\rho x}s$, tổng các bình phương trở thành

$$x^2+\frac{(y-\rho x)^2}{s^2}=\frac{x^2-2\rho xy+y^2}{s^2},$$

vì $s^2x^2+\rho^2x^2=x^2$. Đám mây có độ dày này theo **phân phối chuẩn hai chiều**. Các đường có cùng độ dày là những elip, và khi $\rho>0$ thì trục dài của chúng là đường $y=x$.

Khi $\rho=0$ thì độ dày là tích của một phần chỉ có $x$ và một phần chỉ có $y$. Vậy trong phân phối này, hiệp phương sai bằng 0 là đủ để độc lập.

![Hình 4. Một elip có cùng độ dày. Đường của Oliver là trục dài, đường tốt nhất đi qua hai điểm xa nhất về bên phải và bên trái.](figs/04-vi.svg)

## Món nợ từ câu chuyện thứ tư

Ở đó ta đã tạm tin rằng tổng của hai biến độc lập có phân phối chuẩn thì cũng có phân phối chuẩn. Công thức của đám mây cho thấy lý do. Đổi chỗ $x$ và $y$ cho nhau, nó vẫn như cũ. Vậy $Y$ có cùng phân phối với $X$, tức là phân phối chuẩn.

Bây giờ lấy hai ngọn gió độc lập có phân phối chuẩn, trung bình 0, độ lệch chuẩn 3 và 4. Tổng của chúng có phương sai $9+16=25$. Chia cho 5, ta được $0{,}6\,Z_1+0{,}8\,Z_2$, và đây chính là người con trong công thức với $\rho=0{,}6$, vì $0{,}6^2+0{,}8^2=1$. Vậy tổng bằng 5 lần một biến chuẩn tắc. Với những độ lệch chuẩn khác cũng làm như thế: chia cho căn bậc hai của tổng các phương sai.

## Đọc từ phía những người con

"Thế thì những dòng họ cao lớn sẽ hết dần," Alice nói, "và một trăm năm nữa ai cũng cao 175."

Bác thợ diều đọc danh sách theo chiều ngược lại. Có 35 người con cao từ 187 đến 191, và chiều cao trung bình của cha họ là $182{,}4$. Con cao thì cha cũng bớt cao. Còn trên 189 thì có 22 người cha và 21 người con. Vậy người cao không hết dần. Trong 21 người con ấy, 16 người có cha không tới 189. Mỗi người cha tầm trung hiếm khi có con cao như vậy, nhưng những người cha tầm trung thì rất đông.

::: {.verse}
**Khung cửa**

| Vạch cha bút kẻ trên cao,
| Con về đứng tới vạch nào, chưa hay.
| Nan diều phải cắt hôm nay,
| Phần hơn lấy nửa, mai này đo sau.
| Đến khi anh đứng thẳng đầu,
| Mới hay chênh lệch với nhau mấy phần.
:::

Con cao hơn cha thường xảy ra đến mức nào? Hiệu $Y-X$ cũng làm từ $Z_1$ và $Z_2$, nên nó có phân phối chuẩn với trung bình 0. Hiệp phương sai là $0{,}5\cdot7\cdot7=24{,}5$, và phương sai là $49+49-2\cdot24{,}5=49$. Vậy xác suất để con cao hơn cha là $\frac12$, và xác suất để con cao hơn cha quá 7 xentimét là $0{,}16$, vì 7 đúng bằng một độ lệch chuẩn, và phần ngọn đồi nằm ngoài một độ lệch chuẩn về một phía có chừng ấy diện tích. Trong danh sách, đó là 494 và 161 cặp trong một nghìn. Con ông đầu bếp lại là chuyện khác. Muốn vượt 189, anh phải cao hơn mức 182 thêm 7 xentimét, tức là $1{,}15$ lần độ lệch chuẩn của riêng anh. Tra bảng phân phối chuẩn, xác suất ấy là $0{,}12$.

## Hai ngọn đồi mà không có trứng

Nếu cả hai phân phối biên đều là phân phối chuẩn, có phải lúc nào cũng vẽ được quả trứng? Cho một con diều dạt sang phải một đoạn $X$ có phân phối chuẩn. Với con diều thứ hai, một đồng xu quyết định nó làm giống hệt hay làm ngược lại, nên $Y=X$ hoặc $Y=-X$. Ngọn đồi đối xứng, vì vậy $Y$ cũng có phân phối chuẩn, và hiệp phương sai là 0. Thế mà đám mây là một dấu nhân. Ai biết $X$ thì biết $Y$, chỉ còn thiếu cái dấu, và $X+Y$ bằng 0 trong một nửa số trường hợp. Ở đây cũng vậy, biết hai mép bảng chưa phải là biết bên trong.

![Hình 5. Độ dạt của hai con diều với một đồng xu. Hai phân phối biên đều là phân phối chuẩn, hiệp phương sai là 0, và đám mây là một dấu nhân.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Từ một người cha đến một đám mây.](figs/06-vi.svg)

Thứ hai, con trai ông đầu bếp bước lên cầu thang, và vạch bút chì dừng ở 184. Con diều đã được cắt ở 182. Anh thả nó trên bến cảng đến tối và không nhắc gì đến hai xentimét kia. Giả sử anh cao 189 thì hôm đó cái nan của Oliver vừa khít, mà bát vẫn là cậu rửa.

Sau bữa tối, trên bàn tròn còn lại ba thứ: cọng rơm rút từ cái chổi, hai dải giấy, và 36 tấm thẻ cho một trò chơi mới của bác thợ diều. Với chừng ấy thứ, trong bếp ta tìm ra được điều gì?

## Bí mật toán học

> **Đường thẳng tốt nhất:** cho $X$ và $Y$ có kỳ vọng 0, phương sai 1 và hệ số tương quan $\rho$. Khi ấy với mọi số $t$
>
> $$E[(tX-Y)^2]=(t-\rho)^2+1-\rho^2,$$
>
> và giá trị này nhỏ nhất khi và chỉ khi $t=\rho$.
>
> **Phân phối chuẩn hai chiều:** cho $-1<\rho<1$, và cho $Z_1$, $Z_2$ độc lập, chuẩn tắc. Cặp $X=Z_1$, $Y=\rho Z_1+\sqrt{1-\rho^2}\,Z_2$ có hàm mật độ
>
> $$f(x;\ y)=\frac1{2\pi\sqrt{1-\rho^2}}\exp\Bigl(-\frac{x^2-2\rho xy+y^2}{2(1-\rho^2)}\Bigr).$$
>
> $X$ và $Y$ đều chuẩn tắc, hệ số tương quan của chúng là $\rho$, và chúng độc lập khi và chỉ khi $\rho=0$. Nếu $a$ và $b$ không cùng bằng 0 thì $aX+bY$ có phân phối chuẩn với kỳ vọng 0 và phương sai $a^2+2ab\rho+b^2$.

Ta đọc $\exp(u)$ là "e mũ u". Với kỳ vọng và độ lệch chuẩn khác, ta lấy $\mu_1+\sigma_1X$ và $\mu_2+\sigma_2Y$, trong đó $\mu$ ("muy") là kỳ vọng và $\sigma$ ("xích-ma") là độ lệch chuẩn. Khi ấy đường thẳng tốt nhất có hệ số góc $\rho\,\frac{\sigma_2}{\sigma_1}$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đường hồi quy | Cha hơn trung bình 14, con hơn 7 | Đoán số này từ số kia |
| Sai số nhỏ nhất ở $t=\rho$ | Cái bát có đáy ở $0{,}5$ | So sánh mọi quy tắc một lượt |
| Phân phối chuẩn hai chiều | Đám mây tròn bị đẩy thành quả trứng | Tạo ra những cặp có hệ số tương quan cho trước |
| Đọc cả hai chiều | 22 người cha và 21 người con cao trên 189 | Đừng nghĩ người cao sẽ hết dần |
| Hai phân phối biên đều là phân phối chuẩn | Dấu nhân thay cho quả trứng | Hỏi đến phân phối của cả cặp |

## Thử nghĩ xem

1. Cho $(X;\ Y)$ theo phân phối chuẩn hai chiều trong phần bí mật, với $\rho=0{,}6$. Tính phương sai của $X+Y$ và xác suất để $X+Y>2$.
2. Với số $a$ nào thì hiệp phương sai của $X$ và $Y-aX$ bằng 0? Khi ấy hai số có độc lập không?
3. Mười bạn có điểm kém nhất trong bài kiểm tra thứ nhất được học thêm. Ở bài thứ hai, trung bình của các bạn ấy khá hơn. Điều đó có chứng tỏ việc học thêm có ích không?

::: {.answers}
**Lời giải.** 1. Phương sai là $1+2\cdot0{,}6+1=3{,}2$, căn bậc hai khoảng $1{,}79$. Số 2 bằng khoảng $1{,}12$ độ lệch chuẩn, nên xác suất khoảng $0{,}13$. 2. $\operatorname{Cov}(X;\,Y-aX)=\rho-a$, nên $a=\rho$. Theo cách làm từ hai số độc lập, $Y-\rho X=\sqrt{1-\rho^2}\,Z_2$, và số này độc lập với $X=Z_1$. Với những phân phối khác, ta chỉ chắc được hiệp phương sai bằng 0. 3. Không. Ai được chọn vì điểm rất kém thì ở bài thứ hai tính chung sẽ gần trung bình hơn, có học thêm hay không cũng vậy, nếu điểm số làm thành đám mây giống như chiều cao. Nên rút thăm năm trong mười bạn cho học thêm rồi so với năm bạn kia. Với ít người như vậy, câu trả lời vẫn chưa chắc.
:::

## Ghi chú lịch sử

**Những elip trong một cái bảng.** Năm 1886, Francis Galton công bố chiều cao của 928 người con đã lớn và 205 cặp cha mẹ của họ. Chiều cao của phụ nữ ông nhân với $1{,}08$. Tính chung, những người con chỉ cách chiều cao đứng giữa của mọi người bằng hai phần ba so với cha mẹ, còn theo chiều ngược lại là một phần ba. Khi ông cộng số người ở mỗi bốn ô kề nhau, các đường cùng giá trị là những elip chung một tâm. Ông gửi bài toán, không nhắc gì đến chuyện di truyền, cho nhà toán học J. Hamilton Dickson ở Cambridge, và phép tính của ông này cũng ra những elip ấy. Galton gọi hiện tượng này là "regression towards mediocrity", sự quay về mức tầm thường, và chữ đầu tiên trở thành tên của đường thẳng.

*Nguồn: F. Galton, "Regression towards Mediocrity in Hereditary Stature", Journal of the Anthropological Institute 15, 1886, trang 246 đến 263.*
