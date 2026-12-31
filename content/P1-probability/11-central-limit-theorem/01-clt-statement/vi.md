---
title: Cát chảy qua bàn đinh
form: 2
quote: "Tôi chẳng có gì chống lại cát. Tôi chỉ ngại lúc cát rủ nhau."
by: "Chú bọ cánh cứng ở ô số 12"
---

Ông quản chợ muốn bán cát thành từng phần bằng nhau, và để làm việc ấy ông đã mua một chiếc bàn đinh không biết đếm. Bàn đinh dựng đứng giữa hàng hành và hàng đồng hồ, cao bằng một cánh cửa. Trên cùng có một cái phễu. Dưới phễu, mười hai tầng đinh đồng nhô ra khỏi mặt gỗ, và dưới tầng đinh cuối là mười ba chiếc ô đánh số từ 0 đến 12. Hạt cát rơi trúng một chiếc đinh thì phải lách qua bên trái hoặc bên phải, rồi gặp đinh ở tầng dưới và lại phải chọn lần nữa. "May rủi chẳng thiên vị ai," ông quản chợ nhủ thầm. Thế là ông rút viên phấn sau tai ra, viết lên bảng giá: *Cát, mười ba ô đều nhau, mỗi ô một xu.* Mười ngày nữa, phiên chợ lớn sẽ mở trên ngọn đồi bằng phẳng trông ra biển, và từ giờ tới đó chữ nào trên bảng giá cũng phải đúng. Đến trưa, mấy ô ở giữa đã tràn. Ô số 12 có chín hạt cát và một chú bọ cánh cứng đi bộ từ mặt trước vào. Những phần bằng nhau đã hỏng ở chỗ nào?

## Đường đi thì đều, ô thì không

Trước hết phải nói rõ những gì có thể xảy ra. Ông quản chợ thả từng hạt một, để không hạt nào xô hạt nào, và ở mỗi chiếc đinh, bên trái với bên phải giống hệt nhau. Vì thế ta lấy xác suất của mỗi bên là 1/2, và ta giả sử các đinh độc lập với nhau: biết hạt cát rẽ bên nào ở đinh này chẳng giúp ta đoán được gì về đinh kế tiếp. Đây là một mô hình. Một thỏi nam châm, một chiếc đinh dính hay một cơn gió lùa sẽ làm nó sai.

Alice làm một bàn đinh nhỏ hơn, chỉ có bốn tầng, rồi cô lấy ngón tay dò theo một hạt. Số của ô chính là số lần hạt cát rẽ phải.

![Hình 1. Bàn đinh bốn tầng. Hạt này rẽ phải, trái, phải, phải. Tất cả ba lần rẽ phải, nên hạt nằm ở ô số 3.](figs/01-vi.svg)

Với bốn tầng đinh, có $2\cdot2\cdot2\cdot2=16$ đường đi xuống, và đường nào cũng có cùng xác suất 1/16. Chính ở đây bảng giá đã sai. Các đường đi thì đều nhau, nhưng số đường dẫn tới mỗi ô lại không bằng nhau. Dưới đây, T là rẽ trái, P là rẽ phải.

| Ô | Những đường dẫn tới ô | Số đường |
|---:|---|---:|
| 0 | TTTT | 1 |
| 1 | PTTT, TPTT, TTPT, TTTP | 4 |
| 2 | PPTT, PTPT, PTTP, TPPT, TPTP, TTPP | 6 |
| 3 | PPPT, PPTP, PTPP, TPPP | 4 |
| 4 | PPPP | 1 |

Muốn tới ô 4, hạt cát không được rẽ trái lần nào. Muốn tới ô 2, hạt cát phải rẽ trái đúng hai lần, và rẽ lúc nào cũng được. Bàn đinh lớn có mười hai tầng đinh và $2^{12}=4096$ đường đi. Đếm theo cùng một cách thì có 924 đường dẫn tới ô 6, còn tới ô 12 chỉ có một đường. Cứ 4096 hạt thì khoảng 924 hạt nằm ở ô giữa, còn ô cuối may ra được một hạt. Ông quản chợ thì cứ nghĩ ô nào cũng được 315 hạt.

![Hình 2. Trong 4096 đường đi, bao nhiêu đường dẫn tới mỗi ô. Đường đứt nét là con số mà bảng giá trông vào.](figs/02-vi.svg)

Oliver đứng nhìn ngang đống cát và bảo đấy là một ngọn đồi. Cậu nói phải, và từ đây ta cứ gọi như thế.

## Một vòng quay chẳng công bằng với ai

Ông quản chợ đổ tại những chiếc đinh. Trái, phải, trái, phải: cân bằng đến thế thì tất phải ra một ngọn đồi cân đối. Nhưng ông biết trong chợ mình có một thứ chẳng cân đối chút nào. Cạnh hàng bánh có vòng quay của chợ, chia thành năm phần bằng nhau, ghi các số 0, 0, 0, 1 và 4. Mỗi người khách quay một lượt, vòng quay chỉ số nào thì được lĩnh bấy nhiêu chiếc bánh mật ong. Cứ năm người thì ba người về tay không, và một người ôm về bốn chiếc.

Tính trung bình, mỗi lượt quay tốn $(0+0+0+1+4)/5=1$ chiếc bánh. Đó là **trung bình**. Nhưng phần lớn các lượt quay không ở gần trung bình. Muốn biết chúng thường cách bao xa, ta lấy bình phương khoảng cách tới 1, được 1, 1, 1, 0 và 9, rồi chia trung bình: $12/5=2{,}4$. Đó là phương sai. Căn bậc hai của phương sai, khoảng 1,55 chiếc bánh, là **độ lệch chuẩn**. Con số này cho biết các kết quả nằm tản ra rộng chừng nào.

Bây giờ cho thật nhiều khách quay, rồi đếm tổng số bánh. Mỗi hình dưới đây vẽ các xác suất của tổng, mỗi con số một cột. Các cột này được tính ra chứ không phải do quay thử. Tổng mới bằng một tổng cũ cộng với một lượt quay nữa. Chẳng hạn sau hai lượt, tổng 1 đến từ 0 rồi 1, hoặc từ 1 rồi 0, nên có xác suất $\frac35\cdot\frac15+\frac15\cdot\frac35=\frac6{25}$. Máy tính cộng những cặp như thế rất nhanh.

![Hình 3. Tổng số bánh sau 1, 5, 20 và 100 lượt quay.](figs/03-vi.svg)

Sau một lượt chỉ có ba cột, chẳng thấy đồi nào. Sau năm lượt, hình trông như một hàm răng sún. Sau hai mươi lượt đã có sống lưng, với một cái đuôi dài bên phải. Và sau một trăm lượt thì ngọn đồi đứng đó, tròn và nhẵn, như vừa được rót qua phễu.

::: {.verse}
**Bọ thuê nhà**

| Bọ thuê ô số mười hai,
| Giá thuê đã rẻ, chẳng ai tranh giành.
| "Hạt nào muốn ghé thăm anh,
| Gặp đinh rẽ phải, men quanh lối này.
| Bốn nghìn hạt rót sáng nay,
| Họa may có một hạt bay tới nhà.
| Bao nhiêu cát, bánh đổ ra,
| Giữa thì đầy ụ, bìa là chỗ thưa."
:::

## Chiếc thước biết lớn

Để nguyên các ngọn đồi như thế thì khó mà so sánh. Ngọn đồi của 100 lượt quay nằm quanh số 100, còn ngọn đồi của 400 lượt nằm quanh số 400 và rộng hơn. Nhưng ta biết chính xác chúng dời chỗ ra sao. Trung bình thì cộng được với nhau, nên trung bình của $n$ lượt là $n\cdot1$. Các lượt quay độc lập, mà với những số độc lập thì phương sai cũng cộng được, nên phương sai của $n$ lượt là $2{,}4\cdot n$, và độ lệch chuẩn là $1{,}55\cdot\sqrt n$.

| Số lượt quay | Trung bình của tổng | Độ lệch chuẩn của tổng |
|---:|---:|---:|
| 1 | 1 | 1,55 |
| 25 | 25 | 7,75 |
| 100 | 100 | 15,5 |
| 400 | 400 | 31,0 |

Số lượt quay gấp bốn thì điểm giữa đi xa gấp bốn, mà ngọn đồi chỉ rộng gấp đôi. Vậy hãy để chiếc thước lớn lên cùng ngọn đồi. Ta đặt số 0 của thước ngay dưới điểm giữa, và lấy mỗi nấc thước dài đúng một độ lệch chuẩn. Giả sử một trăm lượt quay tốn 131 chiếc bánh. Như vậy là hơn trung bình 31 chiếc, và $31/15{,}5=2$. Ta nói: tổng này nằm cao hơn điểm giữa 2 độ lệch chuẩn. Với tổng $S_n$ của $n$ con số có trung bình $\mu$ và độ lệch chuẩn $\sigma$, đó là **tổng chuẩn hóa**:

$$Z_n=\frac{S_n-n\mu}{\sigma\sqrt n}$$

Hai chữ cái Hy Lạp này đọc là *muy* và *xích ma*. Với vòng quay của chợ, chúng chẳng là gì khác ngoài số 1 và số 1,55. Dù ban đầu là những con số nào, $Z_n$ cũng có trung bình 0 và độ lệch chuẩn 1. Bây giờ thì có thể đặt các ngọn đồi chồng lên nhau.

![Hình 4. Ba ngọn đồi trên chiếc thước mới: bàn đinh mười hai tầng, hai mươi lăm lượt quay, và tổng của năm con xúc xắc. Trong mỗi hình, các cột có tổng diện tích bằng 1. Đường cong thì cả ba lần chỉ là một.](figs/04-vi.svg)

Đường cong vắt qua ba đống ấy là người quen cũ từ chương 6, **đường cong chuẩn**, hình của phân phối chuẩn. Cái tên này hơi thiệt cho kẻ khác, vì ngày thường ta nghe "chuẩn" là nghĩ tới đúng và sai. Vòng quay của chợ không sai gì cả, chỉ là có một phân phối khác. Ở Hình 4, đỉnh các cột của vòng quay còn ngả sang bên trái đường cong, và quay thêm nhiều lượt nữa thì độ ngả ấy bớt dần.

## Lần nào cũng ngọn đồi ấy

Điều Hình 4 cho thấy với ba đống vẫn đúng với rất nhiều đống khác. Lấy những con số độc lập, có cùng một phân phối, với trung bình $\mu$ và độ lệch chuẩn $\sigma$ là một số hữu hạn khác 0. Khi đó, với mỗi $x$, xác suất để $Z_n$ không quá $x$ càng lúc càng gần phần diện tích dưới đường cong chuẩn ở bên trái $x$, khi $n$ lớn dần. Đó là **định lý giới hạn trung tâm**. Lúc này ta tạm tin. Lý do cho những đồng xu nằm ở truyện 11.3, lý do cho vòng quay nằm ở truyện 11.5.

Ở giới hạn, chỉ còn hai điều về các con số là đáng kể: trung bình và độ lệch chuẩn. Còn hình dạng của chúng quyết định ngọn đồi hiện ra nhanh hay chậm: xúc xắc chỉ cần vài con, vòng quay nghiêng hẳn về một bên thì cần nhiều lượt hơn. Đến lúc ấy, một bảng dùng được cho tất cả:

| Cách điểm giữa không quá | Đường cong chuẩn | 100 lượt quay | 20 con xúc xắc |
|---|---:|---:|---:|
| 1 độ lệch chuẩn | 68,3% | 68,2% | 67,2% |
| 2 độ lệch chuẩn | 95,4% | 95,2% | 95,8% |
| 3 độ lệch chuẩn | 99,7% | 99,7% | 99,7% |

![Hình 5. Các phần diện tích dưới đường cong chuẩn. Khoảng 68% nằm trong một độ lệch chuẩn, 95% trong hai và 99,7% trong ba.](figs/05-vi.svg)

Ông quản chợ nghe hết những điều ấy với vẻ mặt của một người có mười ba ô cát và đúng một khách hàng là chú bọ. Ông chỉ muốn biết một chuyện. Sáng nào cũng có một trăm người đến quay. Bác thợ bánh phải đem tới bao nhiêu chiếc bánh để gần như hôm nào cũng đủ?

Câu hỏi chưa dứt, Oliver đã có câu trả lời: bốn trăm, vì ai cũng có thể quay trúng số 4. Thế thì lúc nào cũng đủ, nhưng thừa quá nhiều. Xác suất để cả một trăm người cùng trúng số 4 là 1/5 nhân với chính nó một trăm lần, và sẽ chẳng ai được thấy một buổi sáng như vậy.

Alice lấy hai độ lệch chuẩn. Bên phải số 2, đường cong chuẩn chừa lại một phần diện tích khoảng 0,023, tức là 44 buổi sáng mới có một buổi. Cao hơn điểm giữa hai độ lệch chuẩn là $100+2\cdot15{,}5=131$ chiếc bánh. Nếu cộng từng xác suất của một trăm lượt quay thì cứ 41 buổi sáng mới có một buổi cần hơn 131 chiếc. Ngọn đồi đã đoán gần đúng, mà chỉ cần biết hai số 1 và 1,55. Ông quản chợ viết lên bảng giá: *131 chiếc bánh.* Nghĩ một lát, ông viết thêm: *Gần như luôn đủ.*

## Vòng quay lười

Sáng hôm sau, một trăm người đã đến mà chỉ mất đúng một chiếc bánh. Sáng hôm sau nữa, cả 131 chiếc hết sạch trước khi đồng hồ đổ hồi đầu tiên, còn bác thợ bánh thì trốn trong thùng bột. Hóa ra ông quản chợ thấy quay một trăm lượt thì vòng quay vất vả quá. Thế là ông chỉ quay một lượt từ sáng sớm, rồi vòng quay chỉ số nào, ông phát cho cả trăm người khách theo số ấy.

![Hình 6. Một trăm lượt quay cho một trăm khách, và một lượt quay cho tất cả. Trong cả hai trường hợp, trung bình đều là 100 chiếc bánh.](figs/06-vi.svg)

Trung bình vẫn là 100 chiếc bánh. Nhưng bây giờ tổng chỉ có thể là 0, 100 hoặc 400, với các xác suất 3/5, 1/5 và 1/5. Hình dạng ấy là của một lượt quay duy nhất, phóng to lên một trăm lần, và khách có đông mấy cũng chẳng thành đồi được. Một trăm con số ấy có cùng phân phối, nhưng không độc lập. Khi các con số độc lập, một số lớn thường được những số nhỏ bù lại. Ở đây cả một trăm số cùng lớn một lúc.

"Có một chiếc bánh biến mất," Alice nói. "Mà tổng thì không thể bằng 1 được." Cả ba người cùng nhìn chú bọ, còn chú bọ thì ngắm cảnh.

## Con đường đã đi

![Hình 7. Đường đi từ bảng giá đến ngọn đồi, và câu hỏi còn lại.](figs/07-vi.svg)

::: {.verse}
**Ngọn đồi nhớ gì**

| Cộng nghìn con số vào nhau,
| Chỗ lồi chỗ lõm phai màu dần đi.
| Trung bình, độ lệch còn ghi,
| Bao nhiêu chuyện khác kể chi cũng thừa.
| Trăm người chung lượt quay bừa,
| Chỉ ba cột đứng lưa thưa chẳng gần.
| Muốn đồi thì phải chuyên cần,
| Trăm người quay đủ trăm lần mới nên.
:::

Bây giờ trên bảng giá có chữ "gần như". Ông quản chợ ngắm hai chữ ấy rất lâu. Ông vẫn bán theo cân, theo thước, theo tá, chứ chưa từng bán thứ gì theo "gần như". Làm sao đo được một đống cột và một đường cong trơn có gần như là một hay không?

## Bí mật toán học

> **Định lý giới hạn trung tâm.** Cho $X_1,X_2,\dots$ độc lập và có cùng phân phối, với trung bình $\mu$ và phương sai $\sigma^2$, trong đó $0<\sigma^2<\infty$. Đặt $S_n=X_1+\dots+X_n$ và
>
> $$Z_n=\frac{S_n-n\mu}{\sigma\sqrt n}.$$
>
> Khi đó, với mỗi số thực $x$, khi $n\to\infty$:
>
> $$\mathbb P(Z_n\le x)\ \to\ \Phi(x)=\int_{-\infty}^x\varphi(t)\,dt,\qquad \varphi(t)=\frac{1}{\sqrt{2\pi}}\,e^{-t^2/2}.$$
>
> **Cách dùng.** Với $n$ lớn: $\ \mathbb P(S_n\le a)\approx\Phi\left(\dfrac{a-n\mu}{\sigma\sqrt n}\right)$.

Cách đọc các ký hiệu: $X_1$ là kết quả của lượt quay thứ nhất, $X_2$ là của lượt thứ hai, và $S_n$ là tổng của $n$ lượt. Ký hiệu $\mathbb P$ đọc là "xác suất để". Chữ $\varphi$ nhỏ, đọc là *phi*, là chiều cao của đường cong chuẩn, còn chữ $\Phi$ hoa là phần diện tích dưới đường cong từ tít bên trái đến $x$. Đó là điều dấu tích phân muốn nói. Mũi tên nghĩa là hiệu của hai bên nhỏ bao nhiêu cũng được, miễn là $n$ đủ lớn. Còn $\sigma^2<\infty$ nghĩa là phương sai là một số hữu hạn. Có những phân phối không được như vậy, và ta sẽ gặp một phân phối như thế ở truyện 11.6.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đường đi đều nhau, ô không đều | Một đường tới ô 12, 924 đường tới ô 6 | Tìm đúng mô hình trước khi đếm |
| Tổng chuẩn hóa | Chiếc thước có nấc dài một độ lệch chuẩn | So sánh những tổng lớn nhỏ khác nhau |
| Định lý giới hạn trung tâm | Đinh, bánh và xúc xắc dưới cùng một đường cong | Tính với một tổng khi chỉ biết trung bình và độ lệch chuẩn |
| 68, 95, 99,7 | Ba dải dưới ngọn đồi | Biết nhanh một kết quả có lạ hay không |
| Độc lập | Một lượt quay cho trăm người khách | Biết khi nào sẽ không có đồi |

## Thử nghĩ xem

1. Trên một bàn đinh khác, đinh bị cong, và hạt cát rẽ phải với xác suất 3/4. Với mười hai tầng đinh, ngọn đồi đứng quanh ô nào?
2. Một chiếc xe chở 400 bao. Mỗi bao nặng trung bình 50 kilôgam, độ lệch chuẩn 2 kilôgam, và các bao độc lập với nhau. Tổng khối lượng nào cao hơn điểm giữa hai độ lệch chuẩn?
3. Vòng quay đã quay một triệu lượt. Từ nay các số 0, 1 và 4 có hiện ra theo hình ngọn đồi không?

::: {.answers}
**Lời giải.** 1. Quanh ô 9, vì số lần rẽ phải trung bình là $12\cdot\frac34=9$. 2. Trung bình là $400\cdot50=20\,000$ kilôgam và độ lệch chuẩn là $2\cdot\sqrt{400}=40$ kilôgam, nên câu trả lời là $20\,080$ kilôgam. Nếu bao nào cũng thừa 2 kilôgam thì tổng là $20\,800$, nhưng những bao độc lập hầu như chẳng bao giờ đồng lòng đến thế. 3. Không. Từng lượt quay vẫn như cũ, và trong một dãy dài, cứ năm lượt thì khoảng ba lượt ra số 0. Định lý nói về tổng của nhiều lượt.
:::

## Ghi chú lịch sử

**Đạn chì thay cho cát.** Trong cuốn sách in năm 1889, Francis Galton tả một chiếc khung có mặt kính, một cái phễu, nhiều hàng đinh và một dãy ngăn. Những viên đạn chì nhỏ chảy qua phễu rồi lắt léo chạy xuống giữa các đinh, theo một lối mà ông gọi là lạ lùng và thú vị. Lần nào đống đạn bên dưới cũng có hình gần như nhau. Ông giải thích rằng mỗi viên đạn gặp phải nhiều chuyện tình cờ nhỏ và độc lập. Hai trang sau, ông gọi quy luật của đường cong này là "quy luật tối cao của Sự Vô Lý". Ông cũng ghi rằng đống đạn sẽ gần đường cong chuẩn hơn nếu có nhiều hàng đinh hơn hẳn, đạn nhỏ hơn và ngăn hẹp hơn.

*Nguồn: F. Galton, Natural Inheritance, Macmillan, 1889, trang 63 đến 66.*
