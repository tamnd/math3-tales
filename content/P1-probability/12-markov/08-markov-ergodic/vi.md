---
title: Ba đêm, một bát sữa
form: 2
quote: "Tôi tìm cái kính ở mọi phòng trong nhà. Sau đó tôi mới bắt đầu tìm hai lần trong cùng một phòng."
by: "Cô thủ thư, mũi dính mực"
---

Sang ngày thứ mười có sương, bà Murloda hâm một nồi sữa. Trong ba đêm, cửa hàng sữa sẽ đặt một bát sữa ở đâu đó trong thành phố, tối nào cũng ngay trước giờ đánh cồng. Nhưng ngay sáng thứ Năm này, bác bán sữa phải biết mỗi tối trong ba tối ấy đặt bát ở đâu. Mà giữa chừng thì chẳng ai biết thêm được gì. Không nhìn thấy dấu chân nào, còn một cái bát cạn thì chẳng nói lên bao nhiêu trong một thành phố có nhiều nhím đến thế.

Họ chỉ có năm trọng lượng: $\frac25$ cho khu vườn và $\frac3{20}$ cho mỗi nơi trong bốn nơi kia.

Phải đặt bát ở ba chỗ nào để xác suất con cọp gặp bát ít nhất một lần là lớn nhất? Được phép chọn cùng một nơi hai lần, hoặc cả ba lần. Oliver muốn ba nơi khác nhau. Cậu bảo cứ đứng đợi mãi ở một góc phố thì coi như bỏ phí hai tối. Còn bạn nghĩ sao? Hãy quyết định trước khi đọc tiếp.

## Một con cọp và bốn mươi hạt đậu

Alice còn vướng một chuyện khác. Các trọng lượng là do bốn mươi hạt đậu cùng đi trong một đêm mà ra. Còn ngoài kia chỉ có một con cọp, và nó đi trong nhiều đêm. Tại sao các trọng lượng lại phải là phần đêm của nó ở từng nơi?

Cô đếm những buổi sáng ở khu vườn, từ đầu cuốn sổ.

| Buổi sáng đầu tiên | 10 | 100 | 400 | 1201 |
|---|:---:|:---:|:---:|:---:|
| ở khu vườn | 5 | 38 | 146 | 471 |
| tỉ lệ | 0,500 | 0,380 | 0,365 | 0,392 |

![Hình 1. Tỉ lệ của khu vườn trong cuốn sổ. Đường này đến gần 2/5, nhưng nó đi vòng vèo.](figs/01-vi.svg)

Không phải bước nào nó cũng gần $0{,}4$ thêm. Nhưng có một lý do khiến nó không thể ở xa mãi. Từ dấu chân ở khu vườn này đến dấu chân ở khu vườn kế tiếp là một chuyến đi, và sau mỗi dấu chân ở khu vườn thì mọi việc bắt đầu lại từ đầu. Vì thế độ dài các chuyến đi là độc lập, và cùng có một phân phối với trung bình $\frac52$ (truyện 12.6). Theo luật mạnh của số lớn ở Chương 10, trung bình của $k$ chuyến đầu tiên tiến tới $\frac52$, với xác suất $1$. Mỗi chuyến đi cho một dấu chân ở khu vườn, nên về lâu về dài cứ $\frac52$ đêm lại có một dấu. Đó chính là tỉ lệ $\frac25$.

Với nơi nào cũng làm được như vậy. Trong một cuộc đi duy nhất kéo dài mãi mãi, tỉ lệ của mỗi nơi tiến tới trọng lượng của nó, với xác suất $1$. Đó là **định lý ergodic**. Nó đúng cả với con cọp thiếc có nhịp, con cọp ở trước mỗi cửa trong bốn cửa vào một phần tư số buổi sáng.

Định lý không nói rằng cuốn sổ chứng minh được các trọng lượng. Tỉ lệ $0{,}392$ cũng khớp với những quy tắc khác.

## Những hạt đậu uống sữa

Bây giờ đến cái bát. Alice lại bày bốn mươi hạt đậu ra, mười sáu hạt cho khu vườn và sáu hạt cho mỗi nơi khác. Hạt nào nằm đúng chỗ đặt bát là đã gặp bát, và cô nhặt nó ra. Những hạt còn lại đi tiếp qua đêm. Cuối cùng cô chỉ việc đếm xem đã nhặt ra bao nhiêu hạt.

Đầu tiên là cách mà Oliver coi thường nhất: khu vườn, khu vườn, khu vườn.

- **Tối thứ nhất.** 16 hạt ở khu vườn được nhặt ra. Còn 24 hạt, mỗi nơi khác 6 hạt. Trong đêm, mỗi nhúm gửi một phần ba về khu vườn: $4\cdot2=8$. Bây giờ mỗi nơi trong bốn nơi kia có 4 hạt.
- **Tối thứ hai.** 8 hạt ở khu vườn được nhặt ra, còn 16 hạt. Trong đêm có $4\cdot\frac43=\frac{16}3$ hạt vào khu vườn.
- **Tối thứ ba.** $\frac{16}3$ hạt ấy cũng được nhặt ra.

Cộng lại là

$$16+8+\tfrac{16}3=\tfrac{88}3\text{ hạt},\qquad\tfrac{88}3:40=\tfrac{11}{15}\approx0{,}733.$$

![Hình 2. Ba tối ở khu vườn. Mỗi dải là cả bốn mươi hạt đậu. Phần màu cam gặp bát sữa tối hôm ấy, phần nhạt vẫn còn đang đi.](figs/02-vi.svg)

Oliver cau mày. Cậu tưởng phải nhiều hơn. Con cọp không ở khu vườn với xác suất $\frac35$, ba lần thì được $\left(\frac35\right)^3=\frac{27}{125}$, vậy xác suất gặp phải là $\frac{98}{125}=0{,}784$. Nhưng tính thế chỉ đúng nếu ba đêm không biết gì về nhau. Con cọp đã không ở khu vườn thì đêm sau nó đến đó với xác suất $\frac13$, mà số này nhỏ hơn $\frac25$.

Vậy rốt cuộc có nên dời bát đi không? Họ thử bốn cách nữa với những hạt đậu.

| Cách đặt | tối thứ nhất | tối thứ hai | tối thứ ba | xác suất gặp |
|---|:---:|:---:|:---:|:---:|
| khu vườn, khu vườn, khu vườn | 16 | 8 | 5⅓ | 11/15 ≈ 0,733 |
| khu vườn, gác diều, khu vườn | 16 | 4 | 8 | 7/10 = 0,700 |
| khu vườn, khu vườn, gác diều | 16 | 8 | 2⅔ | 2/3 ≈ 0,667 |
| gác diều, khu vườn, khu vườn | 6 | 14 | 6⅔ | 2/3 ≈ 0,667 |
| quán trà, khu vườn, gác diều | 6 | 14 | 4 | 3/5 = 0,600 |

Dòng thứ hai cho thấy chạy đi nơi khác thì mất gì và được gì. Tối thứ hai, bát sữa chỉ gặp 4 hạt thay vì 8 hạt. Bù lại, tối thứ ba có 8 hạt ở khu vườn chứ không phải chỉ $5\frac13$, vì ở giữa không ai nhặt bớt hạt nào ở đó. Từng ấy không đủ bù chỗ đã mất.

## Cuốn phim chiếu ngược

Ở dòng thứ ba và dòng thứ tư, số hạt của từng tối khác hẳn nhau, vậy mà cuối cùng tổng lại bằng nhau. Cách này chính là cách kia đọc ngược lại. "Có phải cách nào cũng thế không?" Alice hỏi.

Họ xem lại bảng đậu ở truyện 12.6. Từ khu vườn sang quán trà có hai hạt đi, từ quán trà về khu vườn cũng hai hạt. Từ quán trà sang gác diều hai hạt, và hai hạt đi ngược lại. Trên con đường nào thì hai chiều cũng đông như nhau. Nếu quay phim đêm ấy rồi chiếu ngược, ta sẽ thấy đúng những dòng đi lại như vậy.

Với cả một đường đi thì điều này có nghĩa là: về lâu về dài, xuôi hay ngược nó đều có xác suất như nhau. Chẳng hạn

$$\begin{aligned}\text{khu vườn, quán trà, gác diều:}\quad&\tfrac25\cdot\tfrac18\cdot\tfrac13=\tfrac1{60}\\ \text{gác diều, quán trà, khu vườn:}\quad&\tfrac3{20}\cdot\tfrac13\cdot\tfrac13=\tfrac1{60}\end{aligned}$$

Một đường đi tránh được bát sữa của một cách đặt thì khi đọc ngược, nó tránh được bát sữa của cách đặt đọc ngược. Vậy hai cách ấy tốt như nhau. Cuộc đi có những trọng lượng như thế gọi là **thuận nghịch**. Không phải cuộc đi nào cũng vậy. Với một bánh xe lúc nào cũng quay sang phải thì cuốn phim chiếu ngược lộ ra ngay.

::: {.verse}
**Đọc từ trên xuống, đọc từ dưới lên**

| Bát sữa trắng ngà.
| Sương đêm còn dày.
| Nó vừa đi qua.
| Ta ngủ nào hay.
|
| Ta ngủ nào hay.
| Nó vừa đi qua.
| Sương đêm còn dày.
| Bát sữa trắng ngà.
:::

![Hình 3. Một cuộc đi ba tối, xem như một cuốn phim. Chiếu xuôi hay chiếu ngược, xác suất vẫn như nhau.](figs/03-vi.svg)

## Cả 125 cách

Mỗi tối có năm nơi để chọn, nên có $5\cdot5\cdot5=125$ cách. Chừng ấy là nhiều đậu lắm. Nhưng quy tắc đối xử với bốn nơi trên vòng như nhau, và cách nào đọc ngược thì khỏi phải đếm lại. Vì thế chỉ có mười xác suất khác nhau, và đến tối thì họ có đủ cả mười. Đây là kết quả tốt nhất với mỗi số tối đặt bát ở khu vườn:

| Số tối ở khu vườn | Cách tốt nhất | Xác suất |
|:---:|---|:---:|
| 3 | khu vườn, khu vườn, khu vườn | 11/15 ≈ 0,733 |
| 2 | khu vườn, một nơi khác bất kỳ, khu vườn | 7/10 = 0,700 |
| 1 | chẳng hạn quán trà, khu vườn, gác diều | 3/5 = 0,600 |
| 0 | chẳng hạn quán trà, quán trà, quán trà | 197/480 ≈ 0,410 |

![Hình 4. Cả 125 cách, từ kém nhất đến tốt nhất. Mỗi chấm là một cách.](figs/04-vi.svg)

Cách tốt nhất là cách không ai phải chạy đi đâu. Bát sữa ở khu vườn suốt ba đêm. Oliver nợ cả nhà một chồng bát đĩa phải rửa.

Kết quả này đúng vì họ chẳng biết gì cả. Nếu sáng hôm trước có người thấy dấu chân ở khu vườn, thì cũng cách ấy còn có xác suất $\frac79$. Nếu dấu chân ở quán trà thì lại có cách khác tốt hơn việc đợi ba lần ở khu vườn. Cách nào? Alice ghi câu hỏi này lại cho phòng thí nghiệm.

## Con đường đã đi

![Hình 5. Từ một cuộc đi dài đến một bát sữa.](figs/05-vi.svg)

::: {.verse}
**Oliver chạy, bát sữa nằm**

| Oliver muốn chạy theo:
| nay lên gác gió, mai đèo ra sông.
| Bát kia chẳng chạy lòng vòng,
| nằm yên trong cỏ, chờ mong đêm dài.
|
| Nó không đến? Cứ chờ hoài,
| từ nơi nào cũng có vài ngả ra.
| Cứ ba ngả, một về nhà,
| là vườn có bát sữa ta để dành.
:::

Thế là thứ Năm, thứ Sáu và thứ Bảy, ngay trước chín giờ tối, bác bán sữa đặt bát ở khu vườn, lần nào cũng đúng một chỗ. Rồi tiếng cồng vang lên, các cánh cửa đóng lại. Và sáng nào bác cũng leo hết 112 bậc thang để báo cùng một điều: bát cạn, liếm sạch bong.

"Ba trên ba nhé!" Oliver reo. Bà Murloda lắc đầu. Bà ghi "bát cạn" vào sổ, vì hơn thế thì chẳng ai biết. $\frac{11}{15}$ còn kém $1$ khá xa, bà bảo.

Sáng Chủ nhật, khoảng bảy giờ, sương hít vào một hơi thật sâu, lần đầu tiên sau mười hai ngày. Bà Murloda ghé mắt vào ống nhòm. Bà nhìn rất lâu. Rồi bà cho hai bạn nhỏ nhìn.

Trong khu vườn, bên cạnh cái bát, con mèo Euclid đang ngồi. Nó đen tuyền từ đầu đến đuôi, nhưng sáng nay râu nó trắng. Nó đang rửa mặt, và trông chẳng có vẻ gì là cần phải giải thích.

![Hình 6. Sáng Chủ nhật trong khu vườn.](figs/06-vi.svg)

Sau lưng nó, trên cỏ ướt, có một dấu chân. Chỉ một dấu của một bàn chân, mà cả cái đầu của Euclid đặt lọt vào trong. Bà Murloda chấm bút vào mực, ghi ngày tháng và hai chữ "khu vườn". Trên tấm biển dưới cổng vẫn ghi: "Con cọp có lẽ không ở đây."

## Bí mật toán học

> **Định lý ergodic.** Cho một xích hữu hạn trạng thái, bất khả quy, có phân phối dừng $\pi$. Gọi $V_n(j)$ là số lần ghé thăm $j$ trong $n$ thời điểm đầu tiên. Khi đó với mọi cách xuất phát, với xác suất $1$,
>
> $$\frac{V_n(j)}n\to\pi(j)\qquad(n\to\infty).$$
>
> **Cân bằng chi tiết.** Nếu các trọng lượng $\pi$ có tổng bằng $1$ thỏa mãn
>
> $$\pi(i)\,P(i,j)=\pi(j)\,P(j,i)\quad\text{với mọi }i,j,$$
>
> thì $\pi$ là một phân phối dừng, và xích được gọi là **thuận nghịch**. Nếu nó xuất phát với $\pi$ thì mỗi đường đi có cùng xác suất với chính đường ấy đi ngược lại.
>
> **Ba bát sữa.** Nếu cuộc đi của con cọp xuất phát với $\pi$ và cách đặt được định trước, thì ba đêm ở khu vườn gặp nó với xác suất $\frac{11}{15}$. Trong 125 cách, đây là cách tốt nhất duy nhất.

Cách đọc các ký hiệu: $\pi(i)P(i,j)$ là lượng đi từ $i$ sang $j$ trong một đêm, với bốn mươi hạt đậu thì là hai hạt trong bốn mươi. Nếu cộng đẳng thức cân bằng chi tiết theo mọi $i$ thì vế phải chỉ còn $\pi(j)$, vì hàng của $j$ có tổng bằng $1$. Vì thế các trọng lượng đứng yên. Mũi tên nói rằng tỉ lệ ấy đến gần $\pi(j)$ bao nhiêu tùy ý rồi ở lại đó.

Định lý ergodic không cần chu kỳ bằng $1$, còn định lý hội tụ ở truyện 12.7 thì cần. Lý do với những chuyến đi ở đây chỉ là phác thảo. Cuốn giáo trình còn chỉ ra rằng vài đêm trước lần ghé đầu tiên và sau lần ghé cuối cùng không ảnh hưởng gì.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Định lý ergodic | Tỉ lệ của khu vườn trong cuốn sổ | Một cuộc đi dài thay cho nhiều hạt đậu |
| Đi bằng về | Mỗi chiều hai hạt đậu | Tìm trọng lượng mà không phải giải nhiều phương trình |
| Cuốn phim chiếu ngược | Khu vườn, khu vườn, gác diều, rồi đọc ngược lại | Bớt được một nửa phép tính |
| Những hạt đậu uống sữa | 16, 8, 5⅓ hạt ở chỗ đặt bát | Tính xác suất gặp ít nhất một lần |
| Cách tốt nhất | Một cái bát không chạy | Đếm đã, rồi hãy đi |

## Thử nghĩ xem

1. Bát sữa chỉ đặt ở khu vườn hai tối, và không ai biết dấu chân cuối cùng. Con cọp gặp bát với xác suất bao nhiêu? Nếu các đêm độc lập với nhau thì kết quả là bao nhiêu?
2. Sáu ngôi làng có tám con đường nối với nhau. Mỗi ngày, một người đi bộ chọn một trong những con đường của làng mình đang ở, với xác suất như nhau. Hãy dùng cân bằng chi tiết để chỉ ra rằng các trọng lượng "số con đường của làng chia cho 16" đứng yên.
3. Với ba tối đặt bát ở khu vườn, còn lại bao nhiêu hạt đậu, và sau tối thứ ba chúng ở đâu? Nếu có thêm tối thứ tư ở khu vườn thì xác suất là bao nhiêu?

::: {.answers}
**Lời giải.** 1. $16+8=24$ hạt trong $40$ hạt, tức là $\frac35$. Nếu các đêm độc lập thì được $1-\left(\frac35\right)^2=\frac{16}{25}=0{,}64$. 2. Giả sử làng $i$ có $g$ con đường. Trọng lượng của nó là $\frac g{16}$, và mỗi con đường của nó được chọn với xác suất $\frac1g$. Vậy trên mỗi con đường, mỗi chiều đều có lượng đi là $\frac1{16}$. Các trọng lượng có tổng bằng $1$, vì mỗi con đường trong tám con đường được đếm ở cả hai đầu. 3. Còn $40-\frac{88}3=\frac{32}3$ hạt, mỗi nơi trong bốn nơi kia có $\frac83$ hạt. Đêm sau, một phần ba số đó vào khu vườn, tức là $\frac{32}9$ hạt. Vậy được $\frac{88}3+\frac{32}9=\frac{296}9$ hạt, và xác suất là $\frac{37}{45}\approx0{,}822$.
:::

## Ghi chú lịch sử

**Người lướt mạng ngẫu nhiên.** Năm 1998, hai sinh viên ở Stanford là Sergey Brin và Larry Page mô tả một máy tìm kiếm có tên là Google. Để xếp thứ tự các trang mạng, họ tưởng tượng một người đọc cứ bấm ngẫu nhiên hết liên kết này đến liên kết khác. Thỉnh thoảng người ấy chán và bắt đầu lại ở một trang bất kỳ. Trong công thức của họ, xác suất để người ấy bấm tiếp là $0{,}85$. Trọng lượng của một trang là phần thời gian người ấy ở đó về lâu về dài. Bước nhảy vì chán ấy có ích: không có nó, người đọc sẽ mắc kẹt ở một góc nào đó của mạng, như Oliver ở cái ao.

*Nguồn: S. Brin, L. Page, "The Anatomy of a Large-Scale Hypertextual Web Search Engine", Computer Networks and ISDN Systems 30 (1998), 107-117.*

**Một câu lạc bộ đóng cửa.** Mô hình những quả bóng trong hai cái bình (truyện 12.3) có hai tác giả là Tatiana và Paul Ehrenfest. Trên mỗi con đường của nó, hai chiều cũng cân bằng nhau, và hai ông bà dùng nó để giải thích vì sao nhiệt có vẻ chỉ chạy theo chiều xuôi. Khi Tatiana đến học ở Göttingen, phụ nữ không được vào câu lạc bộ toán. Paul Ehrenfest, cũng đang học ở đó, đã đấu tranh cho đến khi quy định ấy được sửa. Họ cưới nhau năm 1904 và tiếp tục làm việc cùng nhau. Ai nhìn những quả bóng của họ đủ lâu thì không thể biết cuốn phim đang chiếu xuôi hay chiếu ngược.

*Nguồn: MacTutor, "Tatiana Ehrenfest-Afanassjewa" và "Paul Ehrenfest".*
