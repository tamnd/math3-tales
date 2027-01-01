---
title: May rủi từ một quy tắc
form: 2
quote: "Từ ngày có cái máy, chẳng khách nào còn giành ghế với nhau nữa. Họ quay sang cãi nhau với cái máy."
by: "Ông Bodmur, chủ khách sạn"
---

Trong tám chiếc ghế quanh bàn ăn sáng có một chiếc bị cập kênh, và bốn sáng liền Oliver đều ngồi trúng nó. Cậu bắt đầu nghĩ cái ghế có thù với mình.

Khách sạn là của ông Bodmur, một người buồn buồn mà tốt bụng, có nhiều phòng đến nỗi chính ông cũng đếm không xuể. Ngoài sảnh, giữa giá để ô và một con chim trĩ nhồi bông, có cái máy nhỏ bằng đồng thau với một tay quay và một mặt số. Ai xuống ăn sáng thì quay một vòng, mặt số chỉ số nào thì ngồi ghế ấy. Ghế đánh số từ $0$ đến $7$, chiếc cập kênh là ghế số $5$. Như thế chẳng ai trách được ai. Ông Bodmur bảo đó là may rủi, mà đã là may rủi thì cãi làm sao được.

![Hình 1. Bàn ăn sáng. Các mũi tên cho biết cái máy xếp ghế theo thứ tự nào. Ghế số 5 bị cập kênh.](figs/01-vi.svg)

Cô bé Alice đã ghi lại số ghế của cả bốn buổi sáng, và cô đặt tờ giấy xuống cạnh lọ mứt cam. Sáng nào cũng đúng một dãy: $1;6;7;4;5;2;3;0$. Mà Oliver thì sáng nào cũng xuống thứ năm. Vậy may rủi nằm ở đâu?

## Dưới nắp máy

Tối đến, khi tiếng cồng đã vang, cả thị trấn đóng cửa và người ta có thì giờ cho những việc như thế, giáo sư Abel rút trong túi áo gi lê ra một cái tua vít rồi mở máy. Bên trong không có tí may rủi nào. Chỉ có một bánh răng nhân với năm, một cái chốt cộng thêm một, và một bánh xe tám răng bỏ đi từng tám đơn vị một, giữ lại phần dư. Con số trên mặt số là tất cả những gì cái máy biết. Có người quay một vòng thì từ số này nó làm ra số kế tiếp.

![Hình 2. Một vòng quay. Số 6 trên mặt số thành 31, bỏ đi ba lần tám, còn lại 7.](figs/02-vi.svg)

| Trên mặt số | Nhân 5, cộng 1 | Số lần tám bị bỏ đi | Còn lại |
|---:|---:|---:|---:|
| 0 | 1 | 0 | 1 |
| 1 | 6 | 0 | 6 |
| 6 | 31 | 3 | 7 |
| 7 | 36 | 4 | 4 |
| 4 | 21 | 2 | 5 |

Lúc ăn sáng không ai nhận ra. Dãy $1;6;7;4;5;2;3;0$ có để lộ một chút trật tự, vì số lẻ và số chẵn đứng xen kẽ, nhưng mấy ai nhìn danh sách ghế ngồi theo lối ấy. Mà người khách thứ tám lại để số $0$ trên mặt số, nên sáng hôm sau mọi việc bắt đầu lại từ $0$. Cái máy chẳng thù ghét gì Oliver.

Con số mà cái máy giữ được gọi là **trạng thái**. Con số ta đặt vào lúc bắt đầu gọi là **mầm**, hay số khởi đầu. Một quy tắc làm ra từ số khởi đầu cả một dãy dài trông như may rủi thì gọi là **bộ sinh số giả ngẫu nhiên**. Chữ *giả* ở đây rất thật thà: nó báo trước rằng cái may rủi này chỉ là đóng vai.

## Không dài hơn bánh xe

Oliver ước có một cái máy không bao giờ lặp lại. Ông Bodmur có cả một ngăn kéo bánh răng với chốt, thế là họ đem ra thử, lần nào cũng dùng bánh xe tám răng và bắt đầu từ $0$.

| Quy tắc | Mặt số chỉ gì, kể từ 0 | Bao nhiêu số chạy vòng |
|---|---|---:|
| nhân 5, cộng 1 | 0; 1; 6; 7; 4; 5; 2; 3; 0; ... | 8 |
| nhân 5, cộng 2 | 0; 2; 4; 6; 0; 2; ... | 4 |
| nhân 3, cộng 1 | 0; 1; 4; 5; 0; 1; ... | 4 |
| nhân 4, cộng 1 | 0; 1; 5; 5; 5; 5; ... | 1 |

Với quy tắc cuối, cái máy đi hai bước rồi ngồi lì mãi trên chiếc ghế cập kênh. Chuyện quay lại chỗ cũ thì không cách nào tránh được. Mặt số chỉ có tám số. Hãy nhìn chín trạng thái liên tiếp. Trong đó phải có hai trạng thái là cùng một số, vì chín món đồ không thể nằm vào tám cái hộp mà mỗi hộp chỉ một món. Đã cùng một số, lại cùng một quy tắc, thì những gì theo sau cũng giống nhau. Vậy từ lần gặp thứ hai trở đi, dãy số lặp lại đúng những gì đã theo sau lần thứ nhất. Độ dài của phần chạy vòng gọi là **chu kỳ**, và chu kỳ không bao giờ vượt quá số trạng thái.

![Hình 3. Bốn quy tắc trên tám con số. Mỗi mũi tên là một vòng quay. Đường nào rốt cuộc cũng đi vào một cái vòng.](figs/03-vi.svg)

Điều này đúng với mọi cái máy chỉ có hữu hạn trạng thái và chạy theo một quy tắc cố định, dù quy tắc ấy khéo đến đâu. Không ai bỏ được cái vòng. Người ta chỉ có thể làm nó dài đến mức chẳng buổi tối nào đi hết.

::: {.verse}
**Cái máy tám số**

| Nhân năm, cộng một, quay đều,
| Bỏ đi từng tám, còn nhiêu báo liền.
| Khách ngồi cứ tưởng là duyên,
| Nào ngờ dưới nắp chỉ chuyên một bài.
| Tám con số, chẳng thêm ai,
| Chậm là số chín lặp bài đã quen.
| Rồi theo lối cũ mà men,
| Vòng sau giống hệt vòng trên muôn đời.
:::

## Một số nằm giữa 0 và 1

Giáo sư bèn lắp vào một bánh xe lớn hơn. Nó có $2\,147\,483\,647$ răng, chẳng ai ngồi đếm cả, và quy tắc mới là: nhân với $16\,807$, không cộng gì, rồi bỏ đi những vòng trọn. Với bánh xe này đừng bao giờ bắt đầu từ $0$, vì $0$ sẽ mãi mãi là $0$. Từ mọi số khởi đầu khác, cái máy đi qua tất cả các trạng thái còn lại, cả thảy $2\,147\,483\,646$, rồi mới trở về. Ở đây ta không chứng minh điều này. Máy tính đã kiểm tra rồi, và cuối truyện sẽ kể thêm về bánh xe ấy. Nếu mỗi giây quay một vòng thì phải $68$ năm mới đi hết chu kỳ.

Chẳng khách nào cần ngồi ghế số $492\,536\,328$. Vì thế ta đem trạng thái chia cho số răng, và kết quả bao giờ cũng nằm giữa $0$ và $1$. Giáo sư chọn số khởi đầu $2100$, vì tiếng cồng vang lên lúc chín giờ tối, tức là 21:00.

| Vòng quay | Trạng thái | Trạng thái chia cho 2 147 483 647 |
|---:|---:|---:|
| 1 | 35 294 700 | 0,0164 |
| 2 | 492 536 328 | 0,2294 |
| 3 | 1 656 089 158 | 0,7712 |

Dòng đầu có thể kiểm tra bằng bút chì: $2100\cdot16\,807=35\,294\,700$, chưa đủ một vòng bánh xe. Từ đây ta gọi một số như thế là **số công bằng**. Nó phải rơi vào mỗi đoạn của trục số từ $0$ đến $1$ với xác suất đúng bằng độ dài đoạn ấy. Xác suất để số công bằng nhỏ hơn một nửa là $\frac12$, còn xác suất để nó nằm giữa $0{,}2$ và $0{,}3$ là $0{,}1$. Nếu ông Bodmur cần một cái ghế, ông nhân với tám rồi lấy phần nguyên. Số $0{,}2294$ cho $1{,}835$, tức là ghế số $1$.

## Những vệt sọc

Nhưng chu kỳ dài đã đủ chưa? Alice không tin, và cô xin hai bánh xe cỡ vừa, mỗi bánh $1021$ răng. Máy thứ nhất nhân với $10$, máy thứ hai nhân với $65$. Cả hai đều đi qua đủ $1020$ số từ $1$ đến $1020$ rồi mới trở về. Tính trên trọn một vòng, không máy nào ưu ái khúc này của trục số hơn khúc khác. Nếu chỉ xét riêng từng số thì không thể đòi hơn.

Rồi cô nhìn hai số đứng cạnh nhau trong dãy. Mỗi số cho biết đi sang phải bao xa, số ngay sau nó cho biết đi lên bao cao, và cô chấm một chấm. Sau $1020$ vòng quay, máy thứ nhất đã vẽ ra mười vệt sọc.

![Hình 4. Mỗi chấm là một số cùng với số ngay sau nó. Bên trái là quy tắc nhân 10, bên phải là quy tắc nhân 65.](figs/04-vi.svg)

Vì sao thì nhìn là ra. Những số đầu tiên của máy thứ nhất như sau:

| Trạng thái | 37 | 370 | 637 | 244 |
|---|---:|---:|---:|---:|
| Chia cho 1021 | 0,03624 | 0,36239 | 0,62390 | 0,23898 |

Nhân với mười nghĩa là dời dấu phẩy, còn bỏ những vòng trọn nghĩa là vứt chữ số đứng trước dấu phẩy. Thế là số trước mách cho số sau gần hết các chữ số của mình. Thấy $0{,}03624$ là biết tiếp theo sẽ đến $0{,}3624$. May rủi thì không được như vậy: số thứ hai của mỗi cặp phải chẳng bận tâm gì đến số thứ nhất. Trên hình, số sau bằng mười lần số trước, rồi trừ đi $0$, hoặc trừ đi $1$, và cứ thế đến trừ đi $9$. Chừng nào số trừ đi còn như cũ thì cứ nhích sang phải một chút, ta lại lên cao gấp mười chừng ấy, và những chấm như thế nằm trên cùng một đường thẳng. Vậy là có mười đường.

Máy thứ hai cũng vẽ những đường thẳng, có $65$ đường. Chúng rất dốc, sang phải một bước thì lên $65$ bước, và nằm sát nhau đến nỗi mắt không tìm ra. Những hàng chấm xiên mà ta thấy ở bên phải Hình 4 là những hàng khác: chấm của chúng nằm rải trên nhiều đường thẳng khác nhau. Cái máy lớn thì có $16\,807$ đường như thế, chẳng ngòi bút nào đủ mảnh để vẽ chúng rời nhau. Một quy tắc tốt vẫn có hoa văn của nó. Chỉ là hoa văn ấy quá mịn so với câu ta định hỏi.

## Hai lần cùng một buổi tối

Oliver nhận ra rằng cái máy nhỏ chia ghế có thể bắt đầu từ số khác, không nhất thiết từ $0$. Cậu thử hết, và với số khởi đầu $5$ thì chiếc ghế cập kênh rơi vào người khách thứ tám. Cậu tuyên bố đó là số khởi đầu công bằng nhất. Giáo sư hỏi liệu cậu có nói thế không, nếu sáng nào cậu cũng xuống thứ tám.

Số khởi đầu đã quyết định mọi thứ, nên ai thử thật nhiều số rồi giữ lại số vừa ý mình thì không còn hỏi may rủi nữa. Vì vậy trên tường, phía trên con chim trĩ, người ta sơn một điều lệ: *Viết số khởi đầu ra trước, rồi mới được quay.* Số khởi đầu của buổi tối là $2100$.

![Hình 5. Tám số đầu tiên khi bắt đầu từ 2100, một lần nữa từ 2100, rồi từ 2101. Chỗ nào hai chấm che nhau thì một chấm được vẽ cao hơn; độ cao ấy không có nghĩa gì.](figs/05-vi.svg)

Có điều lệ ấy rồi, cái tật từng làm Oliver bực mình lại hóa có ích. Cùng số khởi đầu thì ra cùng một dãy, không sai số nào. Ai phát hiện một chỗ tính nhầm thì cho máy chạy lại cả buổi tối ấy, xem lỗi đã hết chưa. Còn nếu ông Bodmur muốn so hai cách phục vụ trà, ông có thể cho cả hai cách gặp cùng một vận may. Nhưng một buổi tối vẫn là một buổi tối, dù có chạy lại hai lần. Muốn biết chuyện thường xảy ra thế nào thì phải quay nhiều vòng hơn, hoặc dùng thêm những số khởi đầu khác, và phải báo lại tất cả.

Vậy bây giờ ta có gì trong tay? Ta có một cái máy chẳng chứa chút may rủi nào. Ai biết quy tắc và trạng thái thì đọc trước được mọi số sắp tới, nên chớ dùng nó để làm ổ khóa hay giữ bí mật. Còn cho những trò chơi của ta thì ta đặt một giả thiết, và nói thẳng ra: ta tính toán như thể các số của máy đều công bằng, và như thể không số nào mách gì về những số khác. Mấy vệt sọc đã cho thấy một giả thiết như thế có thể sai ra sao. Kiểm tra nó bằng cách nào là chuyện của buổi tối cuối cùng trong chương này.

## Con đường đã đi

![Hình 6. Từ chiếc ghế cập kênh đến một số công bằng.](figs/06-vi.svg)

Ông Bodmur không còn nghĩ đến ghế nữa. Ông ngắm số $0{,}2294$ hồi lâu, và nó làm ông nhớ đến trà. Ở nhà ông, trà đến lúc nào thì hay lúc ấy. Nhiều khách chỉ đợi một lát, vài người đợi rất lâu. Bây giờ ông muốn diễn tập một buổi tối như thế trước khi khách đến. Nhưng cái máy thì coi mọi số như nhau, còn thời gian đợi trà lại không như vậy. Làm sao biến $0{,}2294$ thành một khoảng thời gian đợi trà?

## Bí mật toán học

Máy chỉ có hữu hạn trạng thái. Một quy tắc cố định $f$ đưa trạng thái $x$ đến trạng thái tiếp theo $f(x)$, và một quy tắc nữa biến trạng thái thành số $u$ để đưa ra ngoài.

> **Những cái máy trong truyện:** với các số nguyên $a$ (nhân), $c$ (cộng) và $m$ (số răng của bánh xe)
>
> $$x_{k+1}=(a\,x_k+c)\bmod m,\qquad u_k=\frac{x_k}{m}.$$
>
> **Máy nào cũng lặp lại:** với $N$ trạng thái, từ mỗi số khởi đầu cái máy đi một đoạn dẫn vào rồi chạy vòng, và cả đoạn dẫn lẫn vòng cộng lại có không quá $N$ trạng thái.
>
> **Cùng số khởi đầu thì cùng một dãy.** Mỗi số khởi đầu chỉ cho ta một mẫu. Phải viết số ấy ra trước khi biết kết quả.
>
> **Một giả thiết, không phải định lý:** ta tính như thể $u_1,u_2,\dots$ độc lập và có phân phối đều trên khoảng từ $0$ đến $1$.

Hãy đọc $x_k$ là "trạng thái sau $k$ vòng quay", và $\bmod\,m$ là "giữ phần còn lại sau khi đã bỏ hết những lần $m$ trọn". *Phân phối đều* nghĩa là mỗi đoạn có xác suất bằng độ dài của nó, còn *độc lập* nghĩa là không số nào mách gì về những số khác. Số $u$ không bao giờ bằng $1$, vì số dư luôn nhỏ hơn $m$. Quy tắc có $c>0$ thì có thể cho ra $0$, nên công thức nào lấy lôgarit của $u$ thì phải bỏ qua số ấy. Lượng số đem dùng cũng phải ít hơn chu kỳ rất nhiều, vì hết chu kỳ thì những số cũ quay lại.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Trạng thái và quy tắc | Mặt số và tay quay | Làm ra một dãy số mà không cần may rủi |
| Chu kỳ | Chín trạng thái trên tám con số | Biết rằng máy nào cũng lặp lại |
| Số công bằng | Trạng thái chia cho số răng | Từ đó làm ra mọi kiểu may rủi khác |
| Từng cặp số | Mười vệt sọc | Thấy điều mà từng số riêng lẻ không lộ ra |
| Số khởi đầu | Số 2100 trên tường | Lặp lại một phép tính, chứ không phải lựa kết quả |

## Thử nghĩ xem

1. Một bánh xe có tám răng, quy tắc là nhân $3$, cộng $5$. Hãy viết dãy số bắt đầu từ $0$. Chu kỳ dài bao nhiêu?
2. Một cái máy giữ các số từ $0$ đến $99$. Nó bình phương số đang giữ rồi lấy hai chữ số cuối của kết quả. Bắt đầu từ $4$ thì chuyện gì xảy ra, còn từ $10$ thì sao?
3. Oliver tính một kết quả với số khởi đầu $1$, thấy không ưng, bèn thử $2;3;4;\dots$ cho đến khi ưng thì thôi. Số khởi đầu nào trong đó cũng tốt cả. Vậy sai ở đâu?

::: {.answers}
**Lời giải.** 1. Dãy số là $0;5;4;1;0;\dots$, vậy chu kỳ là $4$. 2. Từ $4$ ta được $16$, $56$ ($256$), $36$ ($3136$), $96$ ($1296$), rồi lại $16$, và cứ thế: một số dẫn vào rồi một vòng gồm bốn số. Từ $10$ ta được $00$, và nó đứng yên ở đó. 3. Kết quả cậu đưa ra chính là kết quả cậu đi tìm, nên nó kể về điều cậu mong hơn là về câu hỏi. Cậu nên chọn số khởi đầu trước khi thấy bất cứ điều gì, hoặc đưa ra tất cả các kết quả.
:::

## Ghi chú lịch sử

**Mang tội.** Năm 1951 người ta in lại một bài nói của John von Neumann về các chữ số ngẫu nhiên, theo bản ghi của George Forsythe. Trong đó có câu: ai nghĩ đến chuyện dùng các phép tính số học để làm ra những chữ số ngẫu nhiên thì dĩ nhiên là đang mang tội. Vậy mà von Neumann vẫn dùng những cách ấy. Theo ông, khi tính toán người ta phải lặp lại được một việc đã làm trước đó để kiểm tra, mà nếu mỗi lần lại dùng những số ngẫu nhiên mới thì không kiểm tra được. Ông gọi chúng là những công thức nấu ăn, nên đánh giá qua món ăn làm ra. Một công thức ông gợi ý là bình phương một số có nhiều chữ số rồi lấy các chữ số ở giữa.

*Nguồn: John von Neumann, Various Techniques Used in Connection with Random Digits, National Bureau of Standards, Applied Mathematics Series 12, 1951, trang 36 đến 38, mcnp.lanl.gov.*

**Bánh xe của giáo sư.** Stephen Park và Keith Miller đã xem hơn 50 cuốn sách giáo khoa tin học có in chương trình tạo số ngẫu nhiên, và năm 1988 họ viết rằng phần lớn các chương trình ấy không đạt yêu cầu. Họ đề nghị lấy quy tắc với $16\,807$ và $2\,147\,483\,647$ làm tiêu chuẩn tối thiểu. Bánh xe lớn này là do Derrick Lehmer gợi ý, còn số nhân là do Lewis, Goodman và Miller đưa ra năm 1969. Họ còn cho người làm máy một phép thử: bắt đầu từ $1$, sau $10\,000$ vòng quay trạng thái phải là $1\,043\,618\,065$. Cái máy lớn trong truyện qua được phép thử này.

*Nguồn: Stephen K. Park và Keith W. Miller, Random Number Generators: Good Ones Are Hard to Find, Communications of the ACM 31 (10), 1988, trang 1192 đến 1201.*
