---
title: Cỗ máy làm tròn
form: 2
quote: "Tôi có bốn ô cửa, thấy gì qua cửa thì tôi trưng ra. Còn lại là chuyện trời mây."
by: "Cỗ máy tính, nếu nó biết nói"
---

Bác giữ cống thà có con số sai còn hơn có con số muộn. Đúng trưa bác rung chuông, quay chiếc bánh lái bằng sắt, và cánh cống đi tới con số mà bác đang có trong tay. Bác bảo cánh cống quay muộn đã làm ngập nhiều hầm nhà hơn cánh cống quay sai.

Thế nên sáng nào nhà cống cũng đi tìm một con số. Alice, Oliver và giáo sư Abel vừa đến ở chơi một tuần, và con số của ngày thứ hai là một số nhỏ. Cánh cống bị rỉ nước. Mỗi giờ có bao nhiêu xô nước lọt qua bên dưới? Bác phải cho đúng chừng ấy nước từ khúc sông trên chảy vào, không thì hồ mỗi ngày một cạn.

Trên tường có chiếc đồng hồ đo cho biết hồ đang chứa bao nhiêu nước. Tám giờ, kim chỉ $62\,384$ xô; chín giờ, $62\,357$ xô. Bác giữ cống không trừ nhẩm. Bác có cỗ máy lo việc ấy: một chiếc hộp đồng có tay quay, bốn ô cửa nhỏ cho bốn chữ số, và một chiếc kim chỉ chỗ của dấu phẩy. Oliver đặt số thứ nhất, đặt số thứ hai, quay một vòng, rồi đọc: 20.

Cô bé Alice cũng vừa làm phép trừ ấy bên lề tờ báo, và cô được 27.

Oliver quay lại lần nữa, vẫn 20. Bác giữ cống lấy giẻ lau mặt đồng, vẻ hơi trách móc. "Máy này chưa phải sửa bao giờ," bác nói. "Có hỏng đâu mà sửa."

## Bốn ô cửa

Chuyện rắc rối đã xảy ra từ trước phép trừ. Bốn ô cửa chứa được bốn chữ số, mà $62\,384$ có năm. Máy không kêu ca gì. Máy trưng ra số gần nhất trong những số trưng được, tức là $62\,380$. Với $62\,357$ thì đó là $62\,360$. Hiệu của hai số này là 20, và máy đã trừ không sai chút nào.

![Hình 1. Số đi vào hộp và số hiện trong các ô cửa. Mũi tên chỉ hàng cuối cùng mà máy còn giữ được.](figs/01-vi.svg)

Cỗ máy này trưng ra được những số nào? Những số có nhiều nhất bốn chữ số, chữ số đầu khác 0, còn chiếc kim cho biết dấu phẩy nằm ở đâu. Vì dấu phẩy trôi được sang trái, sang phải, người ta gọi số như thế là **số dấu phẩy động**. Nhờ vậy, cũng bốn ô cửa ấy mà vừa đo được cái hồ, vừa đo được bề dày sợi tóc. Mọi số khác đều bị làm tròn, và phần bị lệch đi gọi là **sai số làm tròn**.

| Số thật | Trong các ô cửa | Vạch ngay sau đó | Sai số làm tròn |
|---:|---:|---:|---:|
| 0,000712349 | 0,0007123 | 0,0007124 | 0,000000049 |
| 1,23456 | 1,235 | 1,236 | 0,00044 |
| 62,384 | 62,38 | 62,39 | 0,004 |
| $62\,384$ | $62\,380$ | $62\,390$ | 4 |

Bạn cứ hình dung một cây thước, mỗi số mà máy biết là một vạch. Quanh số 1, các vạch cách nhau 0,001. Quanh $62\,000$, chúng cách nhau 10, vì ở đó chữ số thứ tư đếm hàng chục. Số nào cũng bị dời về vạch gần nhất, nên bị dời nhiều nhất là nửa khe hở: ở đây là 5 xô, còn quanh số 1 là 0,0005.

![Hình 2. Cây thước của một cỗ máy nhỏ hơn, chỉ có hai ô cửa. Đến 10 các vạch cách nhau 0,1; sau 10 các vạch cách nhau 1.](figs/02-vi.svg)

Vạch thưa dần, sai số cũng lớn dần theo. Nhưng đem so với chính con số thì ở đâu sai số cũng nhỏ. Một số có bốn chữ số dài ít nhất bằng 1000 khe hở của chính mình, mà bị dời nhiều nhất nửa khe. Vậy máy sai nhiều nhất một phần 2000. Mỗi vòng quay cũng được hứa như thế, và đến đây ta đành tin lời người chế tạo: máy tính ra kết quả đúng rồi mới làm tròn, và làm tròn một lần.

## Một trăm vòng công cốc

Ngày mưa, có một ống dẫn nước từ mái nhà xuống hồ, mỗi phút 3 xô. Oliver muốn biết một trăm phút mưa thì được bao nhiêu. Các ô cửa đang hiện $62\,380$. Cậu cộng 3, các ô cửa hiện $62\,380$. Oliver làm gì cũng làm cho đến nơi đến chốn, nên cậu quay tiếp, đủ một trăm vòng, mỗi vòng cho một phút mưa.

Sau một trăm vòng, tay cậu mỏi nhừ, còn các ô cửa vẫn hiện $62\,380$. Sau vòng đầu, tổng thật là $62\,383$, và vạch gần nhất là $62\,380$. Thế là vòng thứ hai lại bắt đầu đúng từ chỗ vòng thứ nhất đã bắt đầu, và vòng nào sau đó cũng vậy. Ba trăm xô đã đổ vào mà chẳng xô nào tới nơi.

Alice bắt đầu từ đầu kia. Cô cộng một trăm số 3 với nhau trước: 3, 6, 9, cứ thế đến 300. Những số này đều vừa bốn ô cửa, không số nào bị làm tròn. Rồi cô cộng 300 vào hồ trong một vòng quay, và máy hiện $62\,680$.

![Hình 3. Cùng những số ấy, cộng theo hai thứ tự. Vào lần lượt thì bị nuốt mất, vào cùng nhau thì được nhìn thấy.](figs/03-vi.svg)

Ở trường ta học rằng $(a+b)+c$ bằng $a+(b+c)$. Với các con số thì đúng. Với cỗ máy này thì chưa chắc, vì sau mỗi bước máy lại làm tròn. Khi cộng nhiều số to nhỏ khác nhau, hãy bắt đầu từ những số nhỏ.

::: {.verse}
**Một trăm lần cộng ba**

| Cộng ba, rồi lại cộng ba,
| Quay trăm vòng nữa vẫn là số xưa.
| Số to ngồi đó đáp thưa:
| "Từng em bước tới, ta chưa thấy gì.
| Các em gộp lại mà đi,
| Ba trăm một lượt, tức thì ta tăng."
:::

## Số to mang đi những gì

Giờ quay lại chỗ nước rỉ. Ở số thứ nhất máy làm mất 4 xô, ở số thứ hai máy thêm vào 3 xô. So với sáu mươi nghìn thì chẳng đáng gì. Cả hai gộp lại là 7, và kết quả đã thiếu đúng 7. Có điều bây giờ là 7 trên 27.

Sai số không lớn lên. Chính các con số quanh nó đã co lại. Cả hai số đều bắt đầu bằng 62 nghìn 3 trăm, và phép trừ xóa sạch phần ấy, cùng với mọi chữ số đáng tin. Cái còn lại là hiệu của những chữ số cuối, mà những chữ số cuối thì đã bị làm tròn.

![Hình 4. Hai thanh dài, đầu mút hơi nhòe. Bỏ phần dài giống nhau đi thì gần như chỉ còn lại hai đầu nhòe.](figs/04-vi.svg)

Chuyện này gọi là **triệt tiêu chữ số**. Trừ hai số gần nhau, ta có thể mất gần hết các chữ số tốt chỉ trong một vòng quay, mà máy không rung chuông báo. Số 20 trông cũng ngay ngắn như mọi số khác.

Làm thế nào bây giờ? Nếu có cách khác thì đừng tìm một số nhỏ bằng cách lấy hiệu của hai số lớn. Alice cầm một chiếc xô, ngồi xuống dưới cánh cống và hứng chỗ nước rỉ từ mười giờ đến mười một giờ. Cứ hơn hai phút thì đầy một xô, và đến mười một giờ cô đã đổ xô 27 lần. Hai ống tay áo ướt đến tận khuỷu. Nhưng 27 có hai chữ số, mà máy có chỗ cho bốn.

## Bước càng ngắn, số càng tệ

Đôi khi cái ta cần lại chính là một hiệu. Đạo hàm của một hàm số tại một điểm là con số mà các thương tiến đến: đi một bước nhỏ $h$, xem giá trị đã đổi bao nhiêu, rồi chia cho $h$. Bước $h$ càng nhỏ thì càng tốt. Ta đã học như thế, với những con số không bị ai làm tròn.

Sau nhà có một cái hố, càng lên cao càng rộng. Khi nước trong hố sâu $x$ mét, hố chứa $x^3$ mét khối. Hôm nay nước sâu 2,3 mét. Ở đúng độ sâu ấy, thêm mỗi mét thì hố nhận thêm bao nhiêu mét khối? Quy tắc đạo hàm của $x^3$ cho $3x^2$, tức là $3\cdot2{,}3^2=15{,}87$. Vậy ở đây ta biết trước kết quả, và có thể ngồi xem máy làm. Lượng nước ở độ sâu 2,3 mét thật ra là 12,167, còn máy hiện 12,17.

| Bước $h$ | Lượng nước ở độ sâu $2{,}3+h$, trong các ô cửa | Trừ đi 12,17 | Chia cho $h$ |
|---:|---:|---:|---:|
| 0,1 | 13,82 | 1,65 | 16,5 |
| 0,01 | 12,33 | 0,16 | 16 |
| 0,001 | 12,18 | 0,01 | 10 |
| 0,0001 | 12,17 | 0 | 0 |

Thoạt đầu các số tiến lại gần 15,87. Rồi chúng chạy ra xa, và cuối cùng máy bảo cái hố chẳng nhận thêm giọt nước nào.

Có hai sai số khác nhau cùng góp phần. Sai số thứ nhất vẫn có dù chẳng ai làm tròn: càng lên cao hố càng rộng, nên với bước 0,1 ta được 16,57 chứ không phải 15,87. Đó là **sai số phương pháp**. Ở đây nó gần bằng $7h$ và nhỏ dần theo bước. Sai số thứ hai là sai số làm tròn. Mỗi lượng nước có thể lệch 0,005, nên hiệu có thể lệch 0,01, rồi lại bị chia cho $h$. Với $h=0{,}001$, độ lệch này có thể lên tới 10. Bước càng ngắn thì sai số này càng lớn.

![Hình 5. Hai sai số ở cái hố. Bước càng ngắn, sai số phương pháp càng giảm, còn sai số làm tròn lớn nhất càng tăng. Hai đường cắt nhau ở bước khoảng 0,04. Trên cả hai trục, mỗi vạch gấp mười vạch trước.](figs/05-vi.svg)

Vậy bước tốt nhất nằm đâu đó ở giữa, và "càng nhỏ càng tốt" là lời khuyên dở đối với một cỗ máy. Nhưng ở đây còn có cách hay hơn: trừ sẵn trên giấy, trước khi máy kịp làm tròn thứ gì.

$$\frac{(x+h)^3-x^3}{h}=3x^2+3xh+h^2$$

Ở vế phải không còn số lớn nào bị trừ đi một số lớn khác. Với $h=0{,}0001$, bây giờ máy hiện 15,87.

Máy tính bỏ túi của bạn, và máy tính nào cũng thế, đều là họ hàng của chiếc hộp đồng, chỉ có điều nhiều ô cửa hơn. Một loại số thông dụng trong máy tính có chừng mười sáu chữ số. Máy tính đếm theo cơ số hai chứ không theo cơ số mười, nên ngay cả 0,1 cũng bị làm tròn, giống như một phần ba ở đây. Trong hộp đồng, một phần ba là 0,3333, và ba lần như thế được 0,9999. Vậy đừng hỏi máy xem hai kết quả có *bằng nhau* không. Hãy hỏi xem chúng có đủ gần nhau không.

## Con đường đã đi

![Hình 6. Một sai số nhỏ, ba nơi khiến nó thành lớn, và cách chữa ở từng nơi.](figs/06-vi.svg)

Đến trưa, bác giữ cống rung chuông và cho vào hồ mỗi giờ 27 xô. Bác ghi con số vào sổ, nhìn một lúc lâu, rồi hỏi không biết cỗ máy đã bảo bác là 20 từ bao nhiêu năm nay.

Buổi chiều, bưu tá mang đến một tấm thiếp. Một quả bóng gỗ đang trên đường tới đây, dày hai đêximét, và bác giữ cống sẽ phải biết quả bóng chìm sâu bao nhiêu khi nổi trên nước. Việc này không xô nào giúp được, còn con số thì nằm trong một phương trình mà cả nhà chẳng ai giải nổi. Làm sao tóm được một con số khi không tính ra nó?

## Bí mật toán học

> **Số dấu phẩy động.** Máy có $t$ chữ số giữ những số có $t$ chữ số và dời dấu phẩy. Nếu $x$ khác 0 và $\operatorname{fl}(x)$ là số gần $x$ nhất trong các số ấy thì
> $$\lvert\operatorname{fl}(x)-x\rvert\le u\,\lvert x\rvert,\qquad u=\tfrac12\cdot10^{1-t}$$
>
> **Một bước tính.** Mỗi phép $+$, $-$, $\times$ và $:$ cho kết quả đúng, rồi làm tròn một lần.
>
> **Triệt tiêu chữ số.** Nếu $a$ và $b$ mang sai số $e$ và $f$ thì $a-b$ mang sai số nhiều nhất là $\lvert e\rvert+\lvert f\rvert$. Khi $a-b$ nhỏ, sai số ấy có thể là lớn *so với nó*.
>
> **Hai sai số.** Với thương $\dfrac{f(x+h)-f(x)}h$, sai số phương pháp giảm theo $h$, còn sai số làm tròn tăng như $\dfrac1h$.

Cách đọc các ký hiệu: $\operatorname{fl}(x)$ là số hiện trong các ô cửa khi đưa $x$ vào. $\lvert x\rvert$ là độ lớn của $x$, không kể dấu. Số $u$ là sai số làm tròn lớn nhất so với chính con số. Với bốn chữ số, $u=\frac12\cdot10^{-3}$, tức là một phần 2000.

Ta tin hai điều mà không chứng minh: dấu phẩy dời được xa bao nhiêu cũng được, và máy làm tròn mỗi kết quả về vạch gần nhất. Với máy tính có một tiêu chuẩn đòi hỏi điều thứ hai, tên là IEEE 754. Loại số "double" thông dụng có 53 chữ số, nhưng là chữ số trong cơ số hai, chỉ gồm 0 và 1. Như thế bằng khoảng 16 chữ số của ta, và $u=2^{-53}$, vào khoảng $10^{-16}$.

Vì sao $u$ có dạng ấy? Hãy viết $x$ với một chữ số đứng trước dấu phẩy, chẳng hạn $6{,}2384\cdot10^4$. Quanh $x$, các vạch cách nhau $10^{1-t}\cdot10^4$, vạch gần nhất cách $x$ nhiều nhất một nửa khoảng ấy, còn $x$ ít nhất là $1\cdot10^4$. Chia cho nhau thì $10^4$ biến mất.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Số dấu phẩy động | Bốn ô cửa và một chiếc kim | Một chiếc hộp cho cả số lớn lẫn số nhỏ |
| Các vạch thưa dần | Cây thước có khe hở mỗi lúc một rộng | Sai số là một phần của con số, không phải một lượng cố định |
| Số nhỏ cộng trước | Ba trăm xô nước chẳng ai thấy | Cộng những danh sách dài |
| Triệt tiêu chữ số | Hai thanh có đầu nhòe | Thấy chữ số mất ở đâu, và đo thẳng cái hiệu |
| Hai sai số | Một đường đi xuống, một đường đi lên | Chọn bước không quá ngắn |
| Đừng hỏi "có bằng không" | Ba lần một phần ba được 0,9999 | Hỏi "đã đủ gần chưa" |

## Thử nghĩ xem

1. Một cỗ máy có ba ô cửa. Với 4996 và với 0,04996, máy hiện số nào? Ở đó hai vạch cạnh nhau cách nhau bao nhiêu?
2. Trên máy có bốn ô cửa, hãy tính $(5000+0{,}4)+0{,}4$ rồi tính $5000+(0{,}4+0{,}4)$.
3. Máy cần tìm $\sqrt{101}-\sqrt{100}$. Với $\sqrt{101}$ máy hiện 10,05. Hiệu là bao nhiêu? Sau đó dùng $\sqrt{101}-10=\dfrac1{\sqrt{101}+10}$. Vì sao cách này tốt hơn?

::: {.answers}
**Lời giải.** 1. Máy hiện 5000 và 0,0500. Ngay dưới 5000 các vạch cách nhau 10, nên 4990 và 5000 là hai vạch cạnh nhau, và 4996 gần 5000 hơn. Với số nhỏ, các vạch cách nhau 0,0001. 2. Tổng 5000,4 bị làm tròn thành 5000, thêm lần nữa vẫn là 5000. Theo cách kia, 0,4 cộng 0,4 được 0,8, tổng là 5000,8 và máy hiện 5001. 3. Hiệu cho 0,05, chỉ có một chữ số. Phân số cho 1 chia 20,05, và các ô cửa hiện 0,04988. Giá trị thật bắt đầu bằng 0,049876. Ở cách thứ hai không có phép trừ nào, nên không có chữ số nào bị triệt tiêu. Hai cách viết bằng nhau vì $(\sqrt{101}-10)(\sqrt{101}+10)=101-100=1$.
:::

## Ghi chú lịch sử

**Một ghế nghị viện vì ba phần vạn.** Ở bang Schleswig-Holstein của Đức, một đảng phải được ít nhất 5 phần trăm số phiếu mới có ghế trong nghị viện. Sau cuộc bầu cử tháng 4 năm 1992, đảng Xanh có vẻ được đúng 5 phần trăm, và kết quả đã được công bố. Quá nửa đêm mới có người phát hiện rằng thật ra họ được 4,97 phần trăm. Chương trình in tỉ lệ chỉ giữ một chữ số sau dấu phẩy, và nó đã làm tròn lên. Chương trình ấy đã được dùng nhiều năm. Số ghế được tính lại, đảng Xanh mất ghế, còn đảng Dân chủ Xã hội chiếm đa số hơn một ghế.

*Nguồn: D. Weber-Wulff, "Rounding error changes Parliament makeup", The Risks Digest, tập 13, số 37, tháng 4 năm 1992.*

**Năm mươi ba chữ số trong mỗi túi áo.** Năm 1991, David Goldberg viết một bài dài về loại số này, vì theo ông, nhiều người coi đây là đề tài dành cho vài chuyên gia, dù máy tính nào cũng có chúng. Trong bài, ông giải thích tiêu chuẩn IEEE 754. Tiêu chuẩn này có loại số 24 chữ số nhị phân, có loại 53 chữ số nhị phân, và nói rõ phải làm tròn mỗi kết quả thế nào. Ông cũng giải thích sự triệt tiêu trong truyện này và đặt cho nó hai tên. Nếu hai số vốn chính xác, sự triệt tiêu là "lành". Nếu trước đó chúng đã bị làm tròn, đó là "thảm họa".

*Nguồn: D. Goldberg, "What Every Computer Scientist Should Know About Floating-Point Arithmetic", Computing Surveys, tháng 3 năm 1991, bản ở docs.oracle.com.*
