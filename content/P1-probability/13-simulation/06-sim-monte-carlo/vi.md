---
title: Trung bình sai bao nhiêu?
form: 2
quote: "Bữa sáng dọn lúc tám giờ, xê dịch chừng một bữa sáng."
by: "Bảng đen trong khách sạn của ông Bodmur"
---

Mười nghìn bát sữa thì quá nhiều cho một căn bếp, nhưng trên giấy chỉ tốn mực. Một bát sữa được để ở khu vườn trong ba đêm. Nếu con cọp ở khu vườn ít nhất một trong ba đêm ấy thì bát sữa cạn. Cứ $1000$ lượt ba đêm như thế thì bao nhiêu lượt bát sữa cạn?

Cô bé Alice có thể trả lời ngay, vì ở Chương 12 họ đã tính chính xác xác suất này. Cô viết đáp số lên một mẩu giấy, bỏ vào phong bì, dán lại rồi đặt dưới lọ đường. Cái cân mới mua cũng vậy, trước hết phải thử bằng một quả cân đã biết.

## Mười nghìn lần ba đêm

Với câu hỏi này, khi con cọp ở ngoài khu vườn thì ở chốn nào cũng như nhau, vì từ chốn nào trong bốn chốn kia cọp cũng trở lại khu vườn với cùng xác suất $\frac13$. Vậy mỗi lượt cần ba số công bằng, và số nhỏ bao giờ cũng có nghĩa là "khu vườn":

- đêm đầu tiên, nếu số ấy dưới $0{,}4$, vì về lâu dài con cọp ở khu vườn $\frac25$ số đêm,
- sau một đêm ở khu vườn, nếu số ấy dưới $\frac12$,
- sau một đêm ở chốn khác, nếu số ấy dưới $\frac13$.

| Lượt | Ba số công bằng | Số đêm ở khu vườn | Bát cạn |
|---:|---|---:|---:|
| 1 | 0,0164; 0,2294; 0,7712 | 2 | 1 |
| 2 | 0,1653; 0,8112; 0,8143 | 1 | 1 |
| 3 | 0,7937; 0,6159; 0,5225 | 0 | 0 |
| 4 | 0,8551; 0,3544; 0,7744 | 0 | 0 |
| 5 | 0,0272; 0,6014; 0,2694 | 2 | 1 |
| 6 | 0,3704; 0,4137; 0,1662 | 3 | 1 |

![Hình 1. Sáu lượt đầu tiên. Ô màu cam là một đêm ở khu vườn.](figs/01-vi.svg)

Bát cạn tính là $1$, bát còn sữa tính là $0$. Khi đó trung bình của cột cuối chính là tỉ lệ bát cạn. Sau $100$ lượt, trung bình là $0{,}73$; sau $1000$ lượt là $0{,}744$; sau $10\,000$ lượt là $0{,}7307$.

Trung bình như thế ngày càng tiến gần đến xác suất, đó là luật số lớn của Chương 10. Luật ấy đúng với xác suất $1$ nếu các lượt độc lập. Nhưng luật không cho biết lúc này ta đã gần đến mức nào. "Là $0{,}7307$", Oliver tuyên bố và định đi ngủ. Alice hỏi: "Xê dịch bao nhiêu?"

## Xê dịch bao nhiêu

Một lượt cho $1$ hoặc $0$, và lệch khỏi kỳ vọng của mình một khoảng nào đó. Với xác suất $p$, phương sai là $p(1-p)$. Số $p$ thật thì đang nằm trong phong bì, nên họ thay bằng con số có được sau $100$ lượt: $0{,}73\cdot0{,}27=0{,}197$. Căn bậc hai của số này, $0{,}444$, là độ lệch chuẩn của một lượt.

Khi các lượt độc lập, phương sai cộng lại được. Tổng của $n$ lượt có phương sai gấp $n$ lần. Lấy trung bình là chia cho $n$, nên phương sai bị chia cho $n^2$, và rốt cuộc còn $\frac1n$ phương sai của một lượt. Vì thế trung bình thường lệch chừng

$$ \frac{0{,}444}{\sqrt n}. $$

Theo Chương 11, khi $n$ lớn thì sai số của một trung bình như vậy gần đúng tuân theo ngọn đồi. Trên ngọn đồi, $95$ trong $100$ giá trị nằm trong vòng $1{,}96$ lần độ lệch chuẩn. Vậy bên cạnh mỗi trung bình, họ ghi thêm $1{,}96$ lần độ lệch chuẩn của trung bình ấy, và từ đây trở đi "xê dịch" có nghĩa là thế. Nó dựng một hàng rào nhỏ quanh trung bình. Với $0{,}73$, xê dịch $0{,}087$, hàng rào chạy từ $0{,}643$ đến $0{,}817$.

| Số lượt | Trung bình | Xê dịch |
|---:|---:|---:|
| 100 | 0,73 | 0,087 |
| 1000 | 0,744 | 0,027 |
| 10 000 | 0,7307 | 0,0087 |

![Hình 2. Trung bình khi số lượt tăng dần. Dải màu là hàng rào. Trên trục phía dưới, mỗi nấc sang phải là số lượt gấp mười lần.](figs/02-vi.svg)

Từ dòng đầu đến dòng cuối, số lượt gấp $100$ lần mà sai số chỉ nhỏ đi $10$ lần. Đó là do dấu căn ở mẫu số. Ai muốn phần xê dịch là $0{,}01$ thì tính trước được số lượt: lấy $1{,}96\cdot0{,}444$ chia cho $\sqrt n$ phải ra $0{,}01$, vậy $n=\left(\frac{1{,}96\cdot0{,}444}{0{,}01}\right)^2=7573$. Muốn $0{,}001$ thì phải gấp $100$ lần như thế.

::: {.verse}
**Xê dịch bao nhiêu**

| Con số vào một mình,
| Mặt mày trông rất chắc.
| Hỏi sai chừng bao nhiêu,
| Cúi đầu, không dám nhắc.
|
| Trung bình đi ra phố
| Phải có sai số kèm.
| Hàng rào nhỏ hai phía,
| Ai hỏi cứ mời xem.
|
| Hàng rào sát gấp mười,
| Công phải gấp trăm lần.
| Đường đi tìm sự thật
| Đoạn cuối mỏi đôi chân.
:::

## Hàng rào có chỗ hở

Một hàng rào như thế hứa hẹn chính xác điều gì? Alice chia $10\,000$ lượt thành $100$ gói, mỗi gói $100$ lượt. Mỗi gói có trung bình riêng và phần xê dịch riêng, như thể một trăm cô Alice đã tính trong một trăm buổi tối mà không ai biết đến ai. Rồi cô lấy phong bì dưới lọ đường ra. Trong đó ghi $\frac{11}{15}=0{,}7333$, vì sữa chỉ còn nguyên nếu cả ba đêm con cọp đều ở chốn khác, và $1-\frac35\cdot\frac23\cdot\frac23=\frac{11}{15}$.

![Hình 3. Một trăm gói, mỗi gói 100 lượt. Đường thẳng đứng là xác suất chính xác 11/15. Hai khoảng nằm trượt ra ngoài.](figs/03-vi.svg)

Trong $100$ khoảng có $98$ khoảng chứa giá trị thật, hai khoảng thì trượt. Hai gói ấy chẳng làm gì sai. Trung bình của chúng là $0{,}83$ và $0{,}84$, và vận may như thế vẫn có trên đời. Giá trị thật thì vẫn thế, còn mỗi gói lại cho một khoảng khác. Con số $95$ chỉ hứa rằng cách làm này bắt được giá trị thật trong chừng $95$ trên $100$ trường hợp. Ngoài đời ta chỉ có một khoảng và không có phong bì nào, và chẳng ai mách cho biết khoảng của mình có thuộc loại không may hay không.

Còn một điều nữa mà hàng rào không nói. Oliver đã tự ngồi tính một tối, nhưng ở đêm đầu tiên cậu lại hỏi con số có dưới $0{,}5$ không, thay vì $0{,}4$. Cậu được $0{,}7745$, xê dịch $0{,}0082$. Một khoảng gọn gàng và hẹp, còn giá trị thật thì nằm tít bên ngoài. Phần xê dịch chỉ đo may rủi. Quy tắc sai thì phần xê dịch không hay biết, và càng thêm nhiều lượt, ta càng tin chắc vào một con số sai.

## Cặp song sinh ngược vận

Ông Bodmur xoa cánh tay. Có cách nào giảm sai số mà không phải quay thêm không? Ý đầu tiên là của Alice: dùng mỗi số công bằng hai lần. Nếu $u$ công bằng thì $1-u$ cũng công bằng. Vậy mỗi con cọp có thêm một con cọp song sinh, đi theo số $1-u$. Ở lượt $3$, các số là $0{,}7937$, $0{,}6159$ và $0{,}5225$, và con cọp không đêm nào đến khu vườn. Con song sinh nhận $0{,}2063$, $0{,}3841$ và $0{,}4775$. Cả ba đêm con này đều ở đó.

Khi một con gặp vận rủi thì con kia thường gặp may, và khi lấy trung bình của hai con, một phần may rủi triệt tiêu nhau. Cả hai cùng lỡ bát sữa chỉ khi số thứ nhất nằm giữa $0{,}4$ và $0{,}6$, còn hai số kia nằm giữa $\frac13$ và $\frac23$. Xác suất là $\frac15\cdot\frac13\cdot\frac13=\frac1{45}$, tức là chừng $22$ trong $1000$ cặp. Với hai con cọp độc lập thì sẽ là $\frac4{15}\cdot\frac4{15}$, chừng $71$ trong $1000$.

![Hình 4. Một nghìn cặp cọp. Ô đậm cho thấy cả hai con cùng lỡ bát sữa bao nhiêu lần.](figs/04-vi.svg)

$5000$ cặp cho $0{,}7315$, xê dịch $0{,}0075$, mà chỉ phải quay một nửa số vòng. Có điều phải cẩn thận khi tính. Hai con song sinh không độc lập với nhau, nên mỗi cặp chỉ được tính là một giá trị, đó là trung bình của cặp. Sai số được tính từ $5000$ trung bình ấy.

Song sinh không phải lúc nào cũng có ích. Nếu câu hỏi là một số công bằng có cách điểm giữa $\frac12$ hơn $0{,}4$ không, thì $u$ và $1-u$ bao giờ cũng trả lời giống nhau. Khi ấy hai con song sinh chẳng đáng giá hơn một con.

## Một trung bình đã biết trước

Ý thứ hai là của ông Bodmur, làm chủ khách sạn nên quen đếm từng đêm. Về lâu dài, đêm nào con cọp cũng ở khu vườn với xác suất $\frac25$. Vậy trung bình một lượt có $3\cdot\frac25=1{,}2$ đêm ở khu vườn. Với tổng này thì không cần gì phải độc lập, như họ đã biết từ Chương 4. Thế mà $10\,000$ lượt của họ chỉ có $11\,926$ đêm ở khu vườn, tức là $1{,}1926$ đêm mỗi lượt. Hơi ít.

Con cọp đến khu vườn ít quá thì có lẽ số bát cạn cũng ít quá. Hai con số ấy đi với nhau thế nào? Mỗi lượt chấm một điểm: số đêm ở khu vườn tính sang phải, bát sữa, $0$ hoặc $1$, tính lên trên. Chương 8 có quy tắc tìm đường thẳng khớp nhất với các điểm, và đường ấy đi lên chừng $0{,}36$ bát cho mỗi đêm ở khu vườn. Vậy trung bình được chỉnh lại:

$$ 0{,}7307+0{,}36\cdot(1{,}2-1{,}1926)=0{,}7334. $$

![Hình 5. Số đêm ở khu vườn và số bát cạn. Chấm càng to thì trường hợp ấy càng thường gặp, còn đường thẳng là đường khớp nhất với các chấm. Đường này chỉ cho thấy xu hướng, nên ở 0 đêm nó không nhất thiết đi qua chấm ở 0 bát.](figs/05-vi.svg)

Phần chỉnh có trung bình bằng $0$ nên không làm hỏng gì. Nhưng nó bớt được may rủi. Hãy nhìn hai lượt riêng lẻ. Ở lượt $3$, con cọp không có đêm nào ở khu vườn, kém trung bình $1{,}2$ đêm, và bát còn sữa. Giá trị $0$ được chỉnh thành $0+0{,}36\cdot1{,}2=0{,}432$. Ở lượt $6$, con cọp có ba đêm ở khu vườn, hơn trung bình $1{,}8$ đêm. Giá trị $1$ được chỉnh thành $1-0{,}36\cdot1{,}8=0{,}352$. Hai giá trị vốn cách nhau $1$, bây giờ chỉ còn cách nhau $0{,}08$. Tính trên mọi lượt thì phương sai chỉ còn $41$ phần trăm; máy tính đã tính con số này từ các xác suất chính xác.

| Cách làm | Ước lượng | Xê dịch | Đáng giá bằng số lượt thường |
|---|---:|---:|---:|
| 10 000 lượt thường | 0,7307 | 0,0087 | 10 000 |
| 5000 cặp song sinh | 0,7315 | 0,0075 | chừng 13 300 |
| 10 000 lượt đã chỉnh | 0,7334 | 0,0056 | chừng 24 200 |

![Hình 6. Ba con đường đến cùng một con số. Đường thẳng đứng ở 11/15.](figs/06-vi.svg)

Số $0{,}7334$ sát với $0{,}7333$ đến thế là do may. Cái chắc chắn có được nhờ phần chỉnh là một hàng rào hẹp hơn.

## Con đường đã đi

![Hình 7. Từ một lượt đến một con số có kèm sai số.](figs/07-vi.svg)

Chuyện bát sữa thế là xong, và cái tay quay được nghỉ cho nguội. Chỉ còn một vị khách chưa có giường. Với hai phòng bất kỳ trong khách sạn, ông Bodmur nói được phòng này được ưa chuộng gấp mấy lần phòng kia. Nhưng tổng của tất cả các trọng số ấy thì ông không biết, vì ở cuối hành lang ông cứ tìm thấy phòng mới. Mà xác suất là trọng số chia cho tổng. Làm sao rút được một căn phòng với đúng xác suất, khi không ai biết tổng là bao nhiêu?

## Bí mật toán học

Mỗi lượt cho một giá trị $X$ có kỳ vọng $m$ và độ lệch chuẩn $\sigma$. Có $n$ lượt độc lập, và $\overline X$ là trung bình các giá trị của chúng.

> **Ước lượng:** $\overline X$ có kỳ vọng $m$, và với xác suất $1$ thì $\overline X$ tiến tới $m$.
>
> **Sai số:** độ lệch chuẩn của $\overline X$ là $\frac{\sigma}{\sqrt n}$. Khi $n$ lớn, khoảng
>
> $$ \overline X\pm1{,}96\,\frac{\sigma}{\sqrt n} $$
>
> chứa giá trị thật $m$ trong chừng $95$ trên $100$ trường hợp.
>
> **Số lượt:** muốn có sai số $\varepsilon$ thì cần $n=\left(\frac{1{,}96\,\sigma}{\varepsilon}\right)^2$.
>
> **Bớt may rủi:** lấy trung bình từng cặp nếu hai con song sinh thường sai về hai phía ngược nhau, hoặc chỉnh theo một bạn đồng hành $C$ có kỳ vọng $c$ đã biết: $X-b\,(C-c)$.

Hãy đọc $\pm$ là "xê dịch". Trong sách, hàng rào này gọi là *khoảng tin cậy* $95$ phần trăm (confidence interval). Vì không biết $\sigma$, ta ước lượng số ấy từ chính các lượt đã quay; khi $n$ lớn thì điều này hầu như không thay đổi gì. Tất cả đều cần phương sai hữu hạn. Với một phân phối như phân phối Cauchy ở Chương 6, vốn không có kỳ vọng, hàng rào chẳng có giá trị gì. Nếu hai con song sinh có hệ số tương quan $\rho$ thì phương sai của trung bình một cặp bằng $1+\rho$ lần so với hai lượt độc lập. Ở đây $\rho=-\frac14$. Số $b$ tốt nhất là hiệp phương sai của $X$ và $C$ chia cho phương sai của $C$, như với đường thẳng khớp nhất ở Chương 8. Ngọn đồi ở đây được lấy từ Chương 11. Với chỉ $100$ lượt thì ngọn đồi khít đến đâu, ta phải thử, như họ đã thử với các gói.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Xê dịch | Hàng rào quanh mỗi trung bình | Nói rõ mình chắc đến đâu |
| Căn bậc hai của n | Gấp 100 lần số lượt, gần hơn 10 lần | Biết trước cái giá phải trả |
| 95 trên 100 | Các gói và chiếc phong bì | Biết một khoảng hứa điều gì |
| Song sinh | $u$ và $1-u$ | Để may rủi triệt tiêu nhau |
| Bạn đồng hành đã biết | Số đêm ở khu vườn | Chỉnh trung bình mà không cần thêm lượt |

## Thử nghĩ xem

1. Với một câu hỏi khác, $400$ lượt có trung bình $3{,}2$, và độ lệch chuẩn của một lượt là $2$. Khoảng tương ứng là gì? Muốn phần xê dịch là $0{,}02$ thì cần bao nhiêu lượt?
2. Một tờ báo viết: "Xác suất nằm trong khoảng này với độ chắc chắn $95$ phần trăm." Câu ấy sai ở đâu, khi khoảng đã được in ra rồi?
3. Trong $1000$ lượt, một sự cố chưa xảy ra lần nào. Oliver ghi $0$, xê dịch $0$. Hãy dùng xác suất $0{,}003$ để chỉ ra rằng ghi như vậy là quá liều. Bạn có thể dùng $0{,}997^{1000}=0{,}05$.

::: {.answers}
**Lời giải.** 1. Độ lệch chuẩn của trung bình là $\frac{2}{\sqrt{400}}=0{,}1$, vậy khoảng là $3{,}2\pm0{,}196$. Muốn $0{,}02$ thì cần $\left(\frac{1{,}96\cdot2}{0{,}02}\right)^2=196^2=38\,416$ lượt. 2. Giá trị thật không nhảy, và khoảng đã in cũng không nhảy. Khoảng ấy hoặc chứa giá trị thật, hoặc không. Con số $95$ phần trăm thuộc về cách làm: cứ $100$ khoảng làm theo cách này thì chừng $95$ khoảng chứa giá trị thật của mình. 3. Nếu sự cố có xác suất $0{,}003$ thì trong $100$ trường hợp vẫn có $5$ trường hợp mà $1000$ lượt độc lập không có sự cố nào. Vậy mọi xác suất đến chừng $0{,}003$ đều còn hợp với điều đã thấy. Công thức có $\sigma$ ở đây không dùng được, vì ước lượng của $\sigma$ là $0$.
:::

## Ghi chú lịch sử

**Một ván bài xếp.** Năm 1946, nhà toán học Stanislaw Ulam đang dưỡng bệnh và ngồi chơi bài một mình. Ông tự hỏi xác suất xếp trọn một ván Canfield với $52$ lá là bao nhiêu. Ông mất nhiều thời gian tính toán bằng tổ hợp. Rồi ông nghĩ, có lẽ thực tế hơn là cứ xếp bài một trăm lần rồi đếm. Về sau, đồng nghiệp của ông là Nicholas Metropolis kể lại vì sao phương pháp có tên như ngày nay: ông đề nghị cái tên ấy vì Ulam có một ông chú hay vay tiền họ hàng, bởi ông chú "nhất định phải đi Monte Carlo", nơi có sòng bạc nổi tiếng.

*Nguồn: Roger Eckhardt, Stan Ulam, John von Neumann, and the Monte Carlo Method, và Nicholas Metropolis, The Beginning of the Monte Carlo Method, đều trong Los Alamos Science, số đặc biệt 1987, mcnp.lanl.gov.*

**Ba nghìn tấm bìa.** Năm 1908, một người ký tên là "Student" muốn biết trung bình của một mẫu rất nhỏ sai đến đâu. Trước khi tìm được phân phối bằng tính toán, ông đã thử bằng cách rút thăm, và về sau chính những lần rút ấy dùng để kiểm tra kết quả tính. Ông dùng một bảng ghi chiều cao và độ dài ngón giữa bàn tay trái của $3000$ phạm nhân. Các số đo được chép lên $3000$ tấm bìa, xáo thật kỹ rồi rút ra từng tấm một. Cứ bốn tấm liền nhau làm thành một mẫu. Như thế ông có $750$ mẫu bốn số mà không cần cái máy nào.

*Nguồn: Student, The Probable Error of a Mean, Biometrika 6 (1), 1908, trang 1 đến 25, york.ac.uk.*
