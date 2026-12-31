---
title: Cây thước ba điểm
form: 2
quote: "Tôi uốn được, nhưng chỉ uốn đúng bằng chừng ba cái đinh bắt phải uốn, không hơn một sợi tóc."
by: "Thanh nan"
---

Một thùng nước giá một xu, mà thùng mới rót dở cũng tính một xu. Bảng giá của Sở Thủy lợi ghi như vậy, và hôm thứ sáu bác giữ cống phải theo đó viết hóa đơn cho khoảng từ một giờ đến hai giờ chiều chủ nhật vừa rồi.

Bác đo rất cẩn thận. Khi tháo cạn cái hồ nhỏ, nước chảy ra mỗi lúc một chậm, và cứ mười lăm phút bác lại ghi dòng chảy một lần.

| Lúc | 1:00 | 1:15 | 1:30 | 1:45 | 2:00 |
|---|---:|---:|---:|---:|---:|
| Dòng chảy, thùng mỗi giờ | 1000 | 800 | 667 | 571 | 500 |

Nhưng trong mấy số này, số nào là cả giờ đồng hồ? Lấy 1000 thì nhiều quá, vì chỉ đúng khoảnh khắc đầu nước mới chảy mạnh như thế, còn lấy 500 thì ít quá. Giá mà dòng chảy đứng yên ở mức 800 suốt mười lăm phút thì sẽ có 200 thùng chảy ra. Nhưng dòng chảy có đứng yên bao giờ đâu.

Chương 10 có sẵn một bức hình cho chuyện này. Hãy vẽ thời gian theo chiều ngang, dòng chảy theo chiều đứng. Một dải rộng một phần tư giờ, cao 800, có diện tích 200, vậy trong hình này diện tích chính là số thùng. Lượng nước của cả giờ là diện tích nằm dưới đường cong dòng chảy, tức là **tích phân**

$$\int_1^2 f(t)\,dt$$

trong đó $f(t)$ là dòng chảy vào lúc $t$ giờ sau buổi trưa. Mà trên đường cong ấy họ chỉ có năm điểm.

![Hình 1. Năm lần đo và đường cong dòng chảy. Diện tích nằm dưới, từ 1 đến 2, là lượng nước của giờ ấy, tính bằng thùng.](figs/01-vi.svg)

## Những tấm ván

Bác giữ cống quen làm với gỗ và sắt. Bác đóng năm cái đinh lên tường nhà, cao đúng như năm lần đo, rồi gác ván từ đinh này sang đinh kia. Từ lúc ấy đường cong thành một hàng rào, và diện tích của hàng rào thì tính được.

Dưới mỗi tấm ván là một dải có mép trên nằm xiên. Diện tích của dải bằng bề rộng nhân với trung bình của hai chiều cao. Từ một giờ đến một giờ mười lăm, hai chiều cao là 1000 và 800, trung bình là 900, và một phần tư của số ấy là 225 thùng. Bốn dải cộng lại được 697,0. Cách đo này gọi là **quy tắc hình thang**, theo hình dạng của các dải.

Oliver chỉ dùng cái đinh đầu, cái đinh giữa và cái đinh cuối, vì vác hai tấm ván thì nhanh hơn vác bốn tấm. Cậu được 708,3. Một tấm ván duy nhất gác từ đinh đầu đến đinh cuối thì cho 750.

![Hình 2. Vẫn giờ ấy, dưới một tấm ván, dưới hai tấm và dưới bốn tấm. Ván nằm trên đường cong, và khoảng ở giữa là phần tính dôi ra.](figs/02-vi.svg)

Số nào đúng, và số kia sai bao nhiêu? Thường thì chẳng ai nói được, vì chẳng ai biết đường cong. Lần này thì khác. Giáo sư Abel nhận ra cả năm lần đo đều nằm trên một đường cong: 1000 chia cho số giờ tính từ buổi trưa. Ta tin rằng giữa các lần đo cũng vậy. Khi ấy Chương 11 cho diện tích chính xác, bằng 1000 lần logarit tự nhiên của 2, khoảng 693,147 thùng. Ta chỉ dùng con số này để xem ván sai đến đâu.

| Số tấm ván | Diện tích | Dôi ra |
|---:|---:|---:|
| 1 | 750 | 56,9 |
| 2 | 708,3 | 15,2 |
| 4 | 697,0 | 3,9 |
| 8 | 694,1 | 0,97 |

Với dòng cuối, giáo sư lấy các số đo còn thiếu từ đường cong của ông. Bảng cho thấy hai điều. Mọi sai số đều nằm về một phía. Và sai số ở mỗi dòng bằng khoảng một phần tư sai số ở dòng ngay trên.

## Vì sao luôn dôi ra, và vì sao một phần tư?

Đường cong dòng chảy võng xuống, như sợi dây treo ở Chương 8. Đường như thế nằm dưới mọi đoạn thẳng nối hai điểm của nó. Mỗi tấm ván là một đoạn thẳng như vậy, nên tấm nào cũng cao quá, và chẳng sai số nào bù được cho sai số nào.

Còn vì sao một phần tư thì hãy nhìn một tấm ván, rồi nhìn hai tấm dài bằng nửa tấm ấy. Gần một điểm, đường cong rời khỏi đường thẳng gần như theo bình phương khoảng cách. Hôm thứ năm ta đã thấy thế với tiếp tuyến, và với ván cũng vậy. Ván ngắn đi một nửa thì khe hở ở dưới chỉ còn cao chừng một phần tư. Khe hở ấy cũng hẹp đi một nửa, nên diện tích còn chừng một phần tám. Nhưng bây giờ có hai khe hở, mà hai phần tám là một phần tư.

![Hình 3. Chỉ vẽ khe hở giữa ván và đường cong, tất cả cùng một tỉ lệ. Nhiều gấp đôi, hẹp đi một nửa, thấp chừng một phần tư.](figs/03-vi.svg)

Vậy tốn công gấp đôi thì sai số còn một phần tư. Thế cũng không tệ, nhưng nếu muốn thêm chữ số này rồi chữ số nữa thì phải đóng rất nhiều đinh.

::: {.verse}
**Ván và nan**

| Năm đinh đóng dốc trên tường,
| Ván ngay nối thẳng, con đường cao hơn.
| Nước đâu có chảy thẳng trơn,
| Võng qua dưới ván, nên còn dôi ra.
| Thanh nan uốn nhẹ đi qua
| Ba đinh một lượt, thế mà sát ghê.
:::

## Thanh nan biết uốn

"Có phải tại ít đinh đâu," Alice nói. "Tại gỗ đấy chứ."

Đường cong thì cong mà ván thì thẳng. Thế nên cô muốn một thứ uốn được. Bác giữ cống có một thanh nan mỏng, và phải ba người mới ép nổi thanh nan vào ba cái đinh đầu tiên, bác đứng giữa. Đúng lúc ấy Euclid đi dọc bức tường, bác nhìn xuống, và thanh nan bật thẳng ra, hất luôn cái mũ của bác bay qua sân rơi xuống hồ.

Lần thứ hai thì ép được. Qua ba cái đinh không thẳng hàng có đúng một parabol, loại đường cong đơn giản nhất. Thanh nan thật không uốn đúng hẳn như thế, nhưng ta cứ tính như nó uốn đúng. Dưới thanh nan có bao nhiêu diện tích?

Lấy ba cái đinh đầu: 1000, 800 và 667. Một tấm ván gác từ đinh trái sang đinh phải có chiều cao trung bình 833,3. Nhưng đinh giữa thấp hơn số ấy 33,3, nên ở giữa thanh nan võng xuống 33,3. Ở hai đầu thì không võng chút nào. Vậy trung bình võng bao nhiêu? Với parabol, câu trả lời là hai phần ba chỗ võng nhất. Chương 11 cho ta cách tính: trung bình của $1-x^2$ từ $-1$ đến $1$ là $\frac23$. Vậy thanh nan có chiều cao trung bình

$$833{,}3-\frac23\cdot33{,}3=811{,}1$$

và trong nửa giờ có 405,6 thùng chảy ra. Nửa giờ sau, tính y như thế, được 287,7. Cả hai cộng lại là 693,25 thùng.

![Hình 4. Một thanh nan qua ba cái đinh. Ở giữa, nan thấp hơn ván 33,3, còn trung bình thì thấp hơn hai phần ba số ấy.](figs/04-vi.svg)

Vẫn là năm lần đo ấy. Ván sai 3,9 thùng, còn nan sai 0,11 thùng.

Không cần lần nào cũng tính chỗ võng. Gộp tấm ván với hai phần ba kia lại, ta còn một quy tắc ngắn cho mỗi thanh nan:

$$\text{cao trung bình}=\frac{\text{trái}+4\cdot\text{giữa}+\text{phải}}{6}$$

Thử xem: 1000, 3200 và 667 cộng lại được 4867, chia sáu được 811,1. Cái đinh giữa được tính bốn lần, vì chỗ võng được đo ở đó. Đây là **quy tắc Simpson**.

## Được nhiều hơn đã hứa

| Số đoạn | Ván sai | Nan sai |
|---:|---:|---:|
| 2 | 15,2 | 1,3 |
| 4 | 3,9 | 0,11 |
| 8 | 0,97 | 0,0074 |

Sai số của nan giảm nhanh hơn hẳn, từ dòng thứ hai xuống dòng thứ ba giảm chừng 14 lần. Làm tiếp nữa thì con số 14 này tiến dần đến 16. Nan được làm cho parabol. Nan tốt hơn ván thì cũng phải thôi, nhưng sao lại tốt hơn đến thế?

Sau parabol, loại đường cong tiếp theo là đường bậc ba, trong đó có $x^3$. Lấy cái đinh giữa làm số 0. Khi ấy $x^3$ là một cái bập bênh: bên phải nằm trên 0 bao nhiêu thì bên trái nằm dưới 0 bấy nhiêu, và diện tích bằng 0. Quy tắc hỏi trái, giữa, phải, nhận được $-1$, 0 và 1, rồi cũng đáp 0. Đường bậc ba nào cũng là một parabol cộng với vài lần cái bập bênh ấy. Vậy quy tắc đúng với đường bậc ba dù không ai làm ra nó để đo đường bậc ba, và sai số chỉ bắt đầu từ lũy thừa bốn.

![Hình 5. Cái bập bênh x³. Hai diện tích bù nhau, và hai cái đinh ở ngoài cũng bù nhau.](figs/05-vi.svg)

Đó là chỗ sinh ra số 16. Đoạn hẹp đi một nửa thì lũy thừa bốn nhỏ đi 16 lần. Các diện tích cũng hẹp đi một nửa, nhưng số lượng lại gấp đôi, nên hai chuyện này bù nhau. Khung bên dưới cho một cái chặn chính xác, và số 180 trong đó thì ta tin mà không chứng minh.

## Nơi uốn cũng không giúp được

Muốn được như thế, đường cong phải uốn nhẹ nhàng ở mọi chỗ. Trưa chủ nhật, lúc mới tháo hồ, dòng chảy không võng xuống. Dòng chảy vọt lên. Giả sử trong giờ đầu nó tăng theo $1000\sqrt t$. Đường này lúc xuất phát dựng đứng, còn parabol của thanh nan thì không bao giờ dựng đứng được. Chia bốn đoạn thì nan sai 10,1 thùng, chia tám đoạn thì sai 3,6 thùng. Đo gấp đôi số lần mà sai số chỉ giảm chừng 2,8 lần, và ván cũng chẳng khá hơn.

![Hình 6. Một chỗ xuất phát dựng đứng. Thanh nan qua ba cái đinh không theo kịp đường cong.](figs/06-vi.svg)

Một chỗ gãy cũng làm hỏng việc, chẳng hạn khi có người khép bớt cửa cống lúc một giờ hai mươi. Khi ấy phải đóng một cái đinh đúng chỗ gãy và bắt đầu một thanh nan mới từ đó. Còn ở chỗ dốc đứng thì đóng đinh dày hơn.

## Con đường đã đi

![Hình 7. Từ cùng những cái đinh có hai ngả. Ngả thẳng được lợi 4 lần, ngả cong được lợi 16 lần, chừng nào đường cong còn uốn nhẹ.](figs/07-vi.svg)

Hóa đơn ghi 694 xu. Tính bằng ván thì đã thành 698 xu, và có người phải trả tiền cho bốn thùng nước chưa từng chảy.

Trưa, người đưa thư đến lấy hóa đơn. Ông nhìn bức tường, nhìn thanh nan, rồi giở cuốn nội quy của Sở ra đọc to: không được dùng thước cong. Ông muốn một con số đo bằng thước thẳng, sai không quá một phần mười thùng, và trưa mai ông sẽ quay lại. Sau lưng ông, thanh nan bật ra lần nữa, và lần này thì gãy.

Thế là tối thứ sáu không còn thanh nan nào, chỉ còn hai người, mỗi người một con số đo bằng ván: 708,3 và 697,0. Cả hai đều sai. Từ hai con số sai, có làm ra được một con số tốt hơn không?

## Bí mật toán học

> **Quy tắc hình thang.** Chia $[a,b]$ thành $n$ đoạn bằng nhau, mỗi đoạn rộng $h$, và gọi $f_0,f_1,\ldots,f_n$ là chiều cao tại các đầu mút của những đoạn ấy. Khi đó
> $$T_n=h\Bigl(\frac{f_0}2+f_1+f_2+\cdots+f_{n-1}+\frac{f_n}2\Bigr)$$
>
> **Sai số.** Nếu $\lvert f''(x)\rvert\le M$ trên $[a,b]$ và $f''$ liên tục thì $T_n$ sai nhiều nhất $\dfrac{(b-a)h^2}{12}M$. Nếu $f''\ge0$ thì $T_n$ không bao giờ thiếu.
>
> **Quy tắc Simpson.** Cho $n$ chẵn. Khi đó
> $$S_n=\frac h3\bigl(f_0+4f_1+2f_2+4f_3+\cdots+4f_{n-1}+f_n\bigr)$$
>
> **Sai số.** Nếu $f$ có đạo hàm đến cấp bốn và $\lvert f''''(x)\rvert\le M$ trên $[a,b]$ thì $S_n$ sai nhiều nhất $\dfrac{(b-a)h^4}{180}M$. Quy tắc đúng tuyệt đối với mọi đa thức bậc không quá 3.

Cách đọc các ký hiệu: $f''$ là đạo hàm cấp hai, cho biết đường cong cong mạnh đến đâu, còn $f''''$ là đạo hàm cấp bốn. Số $M$ là cái chặn cho độ lớn, và mỗi quy tắc có số $M$ riêng. Trọng số 2 trong $S_n$ thuộc về những cái đinh nơi một thanh nan kết thúc và thanh tiếp theo bắt đầu, vì chúng được tính một lần cho mỗi thanh.

Một phần tư từ đâu ra? Với một đoạn từ $c$ đến $d$, lấy tích phân từng phần hai lần. Dải dưới tấm ván hơn tích phân một lượng bằng

$$\int_c^d\frac{(t-c)(d-t)}2\,f''(t)\,dt$$

Thừa số đứng trước $f''$ bằng 0 ở hai đầu và không chỗ nào nhỏ hơn 0, diện tích của nó là $\dfrac{h^3}{12}$. Có $n$ đoạn, và $n\cdot h=b-a$. Còn lại là $h^2$. Dấu cũng hiện ra ở đây: nếu $f''\ge0$ thì không dải nào bị thiếu.

Với quy tắc Simpson, phép tính dài hơn, phải lấy tích phân ba lần liên tiếp, và ta tin số 180 mà không chứng minh. Ở đó có $h^4$ chứ không phải $h^3$ là nhờ cái bập bênh.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Lượng là diện tích | Một dải dòng chảy và thời gian | Từ vài khoảnh khắc ra cả giờ |
| Quy tắc hình thang | Ván gác trên đinh | Có con số đầu tiên, và biết nó sai về phía nào |
| Mỗi lần một phần tư | Hai khe hở, mỗi khe một phần tám | Biết phải làm tới đâu |
| Quy tắc Simpson | 1, 4, 1 | Vẫn ngần ấy lần đo, sai ít hơn nhiều |
| Bập bênh | $x^3$ tự bù cho mình | Lý do có số 16 |
| Chỗ dốc đứng hoặc chỗ gãy | Thanh nan không theo kịp | Đóng đinh ở đó, hoặc đóng dày hơn |

## Thử nghĩ xem

1. Tính $T_2$ và $S_2$ cho $x^3$ từ 0 đến 2. Diện tích đúng là 4. Quy tắc nào cho kết quả chính xác, và vì sao?
2. Một đường cong vồng lên như nhịp cầu, nên nằm trên các dây cung của mình. Khi ấy ván sai về phía nào?
3. Một quả đồi cao 0 ở bên trái, 9 ở giữa và 36 ở bên phải, rộng 6. Ván cho bao nhiêu, nan cho bao nhiêu? Đường cong là $x^2$.

::: {.answers}
**Lời giải.** 1. Các chiều cao là 0, 1 và 8, và $h=1$. $T_2=0+1+4=5$, còn $S_2=\frac13(0+4+8)=4$. Nan cho kết quả chính xác, vì quy tắc đúng với đường bậc ba. 2. Ván nằm dưới đường cong nên cho thiếu. 3. Ở đây $h=3$. Ván cho $3\cdot(0+9+18)=81$, nan cho $\frac33(0+36+36)=72$. Diện tích đúng là $\frac{6^3}3=72$, và nan cho kết quả chính xác vì $x^2$ là một parabol.
:::

## Ghi chú lịch sử

**Cây que luồn qua lỗ thùng.** Năm 1613, Johannes Kepler cưới vợ lần thứ hai. Trong tiệc cưới, ông để ý người ta đo thùng rượu ra sao: họ luồn chéo một cây que qua lỗ thùng rồi đọc thể tích trên que. Ông bắt đầu thắc mắc sao làm thế mà được. Năm 1615, cuốn sách ông viết về thể tích thùng rượu ra đời ở Linz, dựa trên các công trình của Archimedes. Quy tắc 1, 4, 1 mang tên Thomas Simpson, con một người thợ dệt nước Anh. Chính ông cho biết mình học được quy tắc ấy từ Newton.

*Nguồn: J. V. Field, "Johannes Kepler"; J. J. O'Connor và E. F. Robertson, "Thomas Simpson", MacTutor History of Mathematics Archive, Đại học St Andrews.*
