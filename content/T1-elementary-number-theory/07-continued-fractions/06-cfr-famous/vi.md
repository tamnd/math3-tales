---
title: Ngọn tháp của vị khách nổi tiếng
form: 2
quote: "Cả hai cùng treo mũ lên tôi, làm như tôi phải biết mũ ấy là của ai."
by: "Cái móc áo trong xưởng"
---

Có hai vị khách ngồi trên ghế dài trong xưởng của bác Urradom mà nhất định không chịu xưng tên. "Ai mà chẳng biết chúng tôi," vị thứ nhất nói. Ông này cao và gầy, nhìn cứ có cảm giác lúc mới vào ông thấp hơn một chút. Vị thứ hai tròn quay, ngồi không yên, cứ lăn ra mép ghế rồi lại lăn vào. Mỗi vị đưa ra một tấm danh thiếp, trên đó chỉ có chữ số:

$$2{,}71828\dots\qquad\text{và}\qquad3{,}14159\dots$$

Hai vị muốn được đo, đo cho tới tận đáy. Bác Urradom bảo phần tận đáy thì bác không dám hứa.

Oliver ngồi bên cạnh ghi chép. Tới giờ cậu bé đã xem nhiều ngọn tháp và nghĩ rằng mình biết chúng đi tiếp ra sao. Cậu xin được đọc trước các tầng kế tiếp, trước khi bác đo, và đem một đĩa bánh quy ra đánh cược. Có phải tháp vô tận nào cũng có quy luật, miễn là nhìn đủ lâu? Và một quy luật ta chỉ mới trông thấy thì làm sao biết chắc?

## Vị khách cứ lớn lên

Vị thứ nhất là số $e$. Ở đâu có thứ gì tự sinh sôi từ chính mình thì ở đó gặp ông. Hãy gửi một đồng tiền vào nhà băng, sau một năm nhà băng trả gấp đôi, tức là một đồng vốn sinh một đồng lãi. Hết năm ta có $2$ đồng. Nếu mới nửa năm nhà băng đã trả trước một nửa tiền lãi thì nửa ấy cũng sinh lãi, và ta được $(1+\frac12)^2=2{,}25$ đồng. Trả làm mười hai lần thì được $2{,}613$ đồng, làm $365$ lần thì được $2{,}7146$ đồng.

![Hình 1. Một đồng tiền sau một năm. Lãi trả càng nhiều lần thì càng tới gần số e.](figs/01-vi.svg)

Có người sẽ mong làm giàu nếu nhà băng trả lãi từng giây một. Nhưng số tiền không vượt qua được một mức, và mức ấy là $e=2{,}71828\dots$. Bác Urradom đo, Oliver chép:

$$e=[2;1,2,1,1,4,1,1,6,1,1,8,\dots].$$

Tới số $8$ thì cậu nhìn ra. "Mười!" cậu reo lên khi nhóm kế tiếp còn chưa đo, và đúng là mười thật.

![Hình 2. Những tầng đầu của số e. Giữa hai số 1 luôn là số chẵn kế tiếp.](figs/02-vi.svg)

Dưới nóc, các tầng đi thành từng nhóm ba: $1,2,1$, rồi $1,4,1$, rồi $1,6,1$. Ở nhóm thứ $k$, tầng giữa là $2k$. Tầng $299$ mang số $200$. Thế là có quy luật, vậy mà chẳng có gì lặp lại, vì các số chẵn cứ lớn dần. Có hoa văn không nhất thiết là phải lặp lại. Từ đó suy ra ngay hai điều:

- Tháp không dừng. Vậy $e$ không phải là phân số, vì phân số thì có tháp dừng.
- Tháp không lặp lại. Vậy $e$ không giải được phương trình bậc hai nào có hệ số nguyên, vì số vô tỉ giải được phương trình như thế thì có tháp lặp lại.

Một hàng số nói được cả hai điều. Nhưng hàng số ấy phải đúng cho tới tận đáy, mà không ai nhìn xa đến thế. Các nhóm ba cứ tiếp diễn như vậy mãi, điều này do Euler tìm ra, và người ta chứng minh nó từ chính số $e$ chứ không phải từ các chữ số. Bàn thợ của ta không đủ đồ nghề cho chứng minh ấy, nên ta tạm tin.

Quy luật như thế cũng có ích. Ai cần phân số tốt cho $e$ thì muốn dừng ở đâu cũng được, và chỗ dừng tốt nhất là ngay trên một số chẵn lớn: $\frac{19}7$, $\frac{193}{71}$. Phân số sau chỉ sai chưa tới ba phần trăm nghìn.

## Tấm danh thiếp nói được bao nhiêu?

Vị thứ hai là số $\pi$. Bánh xe đường kính một mét lăn một vòng thì đi được $\pi$ mét. "Hay mình lấy luôn số trên danh thiếp?" Oliver hỏi. Làm vậy đỡ được khối thời gian. Nhưng hãy xem chuyện gì xảy ra khi ta đo tấm danh thiếp thay vì đo khách.

![Hình 3. Tháp của bốn tấm danh thiếp và của chính vị khách. Các tầng màu cam là tầng sai.](figs/03-vi.svg)

| Trên danh thiếp | Tháp của danh thiếp |
|---|---|
| $3{,}14$ | $[3;7,7]$ |
| $3{,}1416$ | $[3;7,16,11]$ |
| $3{,}14159$ | $[3;7,15,1,25,1,7,4]$ |
| $3{,}14159265$ | $[3;7,15,1,288,1,2,1,3,1,7,4]$ |

Tháp nào ở đây cũng dừng, và buộc phải dừng, vì số thập phân có chữ số cuối cùng là một phân số. Những tầng trên thì đúng, những tầng dưới là chuyện nhảm. Khổ nỗi chuyện nhảm trông cũng ngay ngắn y như chuyện thật. Số $288$ ở tấm cuối đáng lẽ phải là $292$.

Vậy tin được bao nhiêu tầng của một tấm danh thiếp? Có một phép thử đơn giản. Danh thiếp ghi $3{,}14159265$ thì khách nằm giữa $3{,}14159265$ và $3{,}14159266$. Ta đo cả hai đầu:

$$\begin{gathered}3{,}14159265=[3;7,15,1,288,\dots]\\3{,}14159266=[3;7,15,1,299,\dots]\end{gathered}$$

Những con số có các tầng đầu là $3,7,15,1$ lấp đầy một đoạn trên trục số, không hở chỗ nào. Hai đầu của danh thiếp cùng nằm trong đoạn ấy thì khách cũng nằm trong đó. Vì thế bốn tầng này là chắc chắn, tầng thứ năm thì không. Nếu có mười chữ số sau dấu phẩy thay vì tám, ta chắc chắn được cả số $292$. Nói chung, cứ mỗi tầng tháp ngốn chừng một chữ số.

## Đĩa bánh quy của Oliver

Lần này bác Urradom dùng một giá trị thật nhiều chữ số. Sau số $292$ to tướng là $1,1,1,2,1,3,1$. Oliver đặt bút xuống. Một rồi một, một rồi hai, một rồi ba, lại một: con số tăng dần, và xen giữa luôn có số $1$. Vậy tầng kế tiếp là $4$. Cậu đẩy đĩa bánh quy ra giữa bàn.

![Hình 4. Các tầng của số pi từ 5 đến 12. Một quy tắc đúng suốt bảy tầng, và tầng thứ tám.](figs/04-vi.svg)

Tầng ấy là $14$. Oliver bảo trong đó cũng có số $4$ đấy chứ, chỉ là có ai đứng chắn phía trước. Vị khách tròn lấy một chiếc bánh. Chuyện này ông quen rồi.

Mà cũng không phải tại xui. Giáo sư Abel vốn theo dõi những việc như vậy, và ông biết rằng tới tháng Mười một năm $2025$, người ta đã tính được $653\,520\,000\,000$ tầng của $\pi$. Chưa ai tìm thấy quy luật nào trong đó. Có quy luật hay không thì chưa ai biết.

::: {.verse}
**Oliver đánh cược**

| Một, một, lại một, hai,
| Một, ba, một, chẳng sai.
| Oliver đặt cược:
| "Tầng kế: bốn, chứ ai!"
|
| Cửa mở, mười bốn tới,
| Chùi chân rồi cúi chào:
| "Số bốn tôi mang đủ,
| Có số một dẫn vào."
:::

## Đoạn đầu không chứng minh được gì

Vì sao đã thấy nhiều tầng mà vẫn chẳng ăn thua? Lấy bốn tầng $3,7,15,1$. Những ngọn tháp nào bắt đầu như thế?

![Hình 5. Ba ngọn tháp có đoạn đầu giống nhau. Sau tầng 3, mỗi ngọn đi một ngả.](figs/05-vi.svg)

Ta có thể dừng ngay ở đó, và được phân số $\frac{355}{113}$. Ta có thể viết đi viết lại bốn tầng ấy, và được một con số giải phương trình bậc hai $113y^2=249y+333$, bằng khoảng $3{,}14157$. Hoặc ta đi tiếp với $292$ và tới $\pi$. Thay bốn tầng bằng bốn tỉ tầng thì cũng vậy. Bên dưới một đoạn đầu, dài đến mấy cũng thế, vẫn đủ chỗ cho một ngọn tháp dừng lại, một ngọn lặp lại và một ngọn chẳng dừng cũng chẳng lặp.

Cho nên không thể đọc ra quy luật chỉ từ những tầng đã thấy. Quy luật phải đến từ chính con số: với $\sqrt{14}$ là từ bình phương của nó, với $e$ là từ cách nó lớn lên. Với $\pi$ thì chưa ai tìm được đường.

Ngay cả câu hỏi đơn giản là tháp của $\pi$ có dừng hay không cũng bỏ ngỏ rất lâu. Năm $1768$, Johann Heinrich Lambert chứng minh rằng nó không dừng. Hãy hình dung một con đường lên dốc, và đo góc dốc bằng độ dài cung mà góc ấy cắt ra trên đường tròn bán kính $1$. Độ dốc cho biết cứ tiến một mét thì lên cao mấy mét. Dùng một loại tháp khác dành cho độ dốc, Lambert chứng minh rằng: nếu độ dài cung là phân số (khác $0$) thì độ dốc không phải là phân số. Bây giờ lấy con đường có góc bằng nửa góc vuông. Tiến một mét thì nó lên một mét, vậy độ dốc là $1$, mà $1$ là phân số. Vì thế độ dài cung không phải là phân số. Cung ấy bằng một phần tám đường tròn, tức là $\frac\pi4$. Giả sử $\pi$ là phân số thì một phần tư của nó cũng là phân số. Vậy $\pi$ không phải là phân số, và tháp của nó không có tầng cuối.

Người ta cũng biết tháp của $\pi$ không lặp lại. Điều này đến từ một chứng minh chẳng dính gì đến tháp, và ta tạm tin.

## Một nghìn tầng

Không tìm được quy luật cho tầng kế tiếp thì vẫn còn cách đếm. Alice kiểm một nghìn tầng đầu dưới nóc của $\pi$. Số $1$ có mặt $413$ lần, số $2$ có $178$ lần, số $3$ có $82$ lần. Tầng lớn nhất là tầng $431$, mang số $20\,776$. Rồi bác Urradom cho bốc thăm từng chữ số để có một con số ngẫu nhiên, sau đó thêm ba nghìn con số nữa, và Alice cũng đếm.

| Số trên tầng | $\pi$, một nghìn tầng | Các số bốc thăm | $e$, ba trăm tầng |
|---|---:|---:|---:|
| $1$ | $41\%$ | $42\%$ | $67\%$ |
| $2$ | $18\%$ | $17\%$ | $0{,}3\%$ |
| $3$ | $8\%$ | $9\%$ | $0\%$ |
| $4$ | $7\%$ | $6\%$ | $0{,}3\%$ |
| lớn hơn $4$ | $26\%$ | $26\%$ | $33\%$ |

Vị khách không theo luật nào trông giống hệt một con số do may rủi sinh ra. Nhưng sao may rủi lại chuộng số $1$ đến thế? Vì các con số là những tấm bia to nhỏ khác nhau. Ở mỗi tầng, phần dư $t$ nằm giữa $0$ và $1$, và tầng kế tiếp là phần nguyên của $\frac1t$. Với mọi $t$ trên $\frac12$, tức là nửa đoạn thẳng, kết quả là $1$. Từ $\frac13$ đến $\frac12$, tức là một phần sáu đoạn thẳng, kết quả là $2$. Từ $\frac14$ đến $\frac13$, một phần mười hai, kết quả là $3$.

![Hình 6. Đoạn thẳng của các phần dư. Phần dư rơi vào đâu thì tầng kế tiếp là số ấy.](figs/06-vi.svg)

Nếu phần dư rơi vào chỗ nào cũng đều như nhau thì sẽ có $50$ phần trăm số $1$, $17$ phần trăm số $2$ và $8$ phần trăm số $3$. Ở tầng một thì đúng như vậy. Càng xuống sâu, những phần dư nhỏ càng hay gặp hơn một chút, vì phần dư nào cũng sinh ra từ phép lấy $1$ chia cho một phần dư khác, và các tỉ lệ dừng lại ở $41{,}5$; $17{,}0$ và $9{,}3$ phần trăm. Gauss đã biết luật này, còn Kuzmin chứng minh nó. Luật đúng với hầu hết mọi con số: bốc thăm một con số thì xác suất nó phạm luật bằng không. Chứng minh ấy không vừa bàn thợ của ta, nhưng bảng đếm ở trên cho thấy luật đang làm việc.

![Hình 7. Một nghìn tầng của số pi vẽ thành thanh, luật may rủi vẽ thành chấm.](figs/07-vi.svg)

"Hầu hết" không phải là "tất cả". Tháp của $\sqrt2$ chỉ có số $2$, còn $e$ có tới hai phần ba là số $1$. Thế $\pi$ thì sao? Trong một nghìn tầng, nó tuân theo luật, và những người đếm xa hơn cũng chưa báo điều gì khác. Rằng nó tuân theo mãi mãi thì người ta mới thấy chứ chưa chứng minh được.

## Con đường đã đi

![Hình 8. Từ hai tấm danh thiếp đến tấm bản đồ của mọi ngọn tháp.](figs/08-vi.svg)

Bác Urradom vẽ bản đồ của mọi ngọn tháp lên mặt sau hai tấm danh thiếp.

| Ngọn tháp | Con số | Ví dụ |
|---|---|---|
| dừng lại | là phân số | $\frac{100}{23}=[4;2,1,7]$ |
| lặp lại | giải được một phương trình bậc hai | $\sqrt{14}=[3;\overline{1,2,1,6}]$ |
| có quy luật mà không lặp lại | không thuộc hai loại trên | $e=[2;1,2,1,1,4,1,\dots]$ |
| không thấy quy luật | không thuộc hai loại đầu, ngoài ra chưa biết gì thêm | $\pi=[3;7,15,1,292,\dots]$ |

Hai hàng đầu đã trọn vẹn: ta biết đích xác những số nào thuộc về đó. Giữa hai hàng cuối không có hàng rào thật, chỉ có mép của những điều con người đã tìm ra.

::: {.verse}
**Hai vị khách**

| Khách đầu leo bậc thang ngay,
| Hai, bốn, sáu, tám, bậc này kế sau.
| Đỉnh thang chẳng biết nơi đâu,
| Mà hỏi bậc tới, có câu đáp liền.
|
| Khách sau lăn tới trước hiên,
| Tầng to tầng nhỏ, ghi nguyên cả chồng.
| Ghi hơn trăm tỉ, vẫn không
| Thấy ra quy luật, dù trông đã nhiều.
:::

Ra tới cửa, vị khách gầy phải cúi đầu. Lúc vào ông đi lọt cơ mà. Vị khách tròn thì đã lăn tít cuối ngõ. Oliver ăn nốt chiếc bánh quy cuối cùng, còn bác Urradom giao cho hai bạn nguyên một ngăn kéo đầy giấy, kéo và dây. Bao nhiêu thứ trong xưởng này xưa nay đều do bác đo, bác bảo thế. Còn trên bàn của chính mình, ta tự tìm ra được gì về những ngọn tháp?

## Bí mật toán học

> **Định lý 1 (Euler).** $e=[2;1,2,1,1,4,1,1,6,1,\dots]$, tức là $a_0=2$ và với mỗi $k\ge1$
>
> $$a_{3k-2}=1,\quad a_{3k-1}=2k,\quad a_{3k}=1.$$
>
> Do đó $e$ là số vô tỉ và không phải số vô tỉ bậc hai.
>
> **Định lý 2 (Lambert).** Nếu $x\ne0$ là số hữu tỉ thì $\tan x$ là số vô tỉ. Vì $\tan\frac\pi4=1$ nên $\pi$ là số vô tỉ.
>
> **Định lý 3 (Gauss, Kuzmin).** Chọn ngẫu nhiên $x$ trong khoảng từ $0$ đến $1$. Khi $n$ tăng, xác suất để $a_n=k$ tiến tới
>
> $$\log_2\left(1+\frac1{k(k+2)}\right).$$
>
> **Những tầng chắc chắn.** Nếu hai số có cùng các tầng đầu $a_0,\dots,a_n$ thì mọi số nằm giữa chúng cũng có các tầng ấy.

Số hữu tỉ là phân số, số vô tỉ là số không viết được thành phân số. Số vô tỉ bậc hai là số vô tỉ thỏa mãn một phương trình $Ax^2+Bx+C=0$ với hệ số nguyên không đồng thời bằng $0$. Ký hiệu $\tan x$ là độ dốc của con đường có độ dài cung $x$. Ký hiệu $\log_2 z$ hỏi rằng $2$ lũy thừa mấy thì bằng $z$. Với $k=1,2,3$, luật cho ra $0{,}415$; $0{,}170$ và $0{,}093$. Với cả ba định lý, ta đã xem điều gì suy ra từ chúng, còn bản thân chúng thì chưa chứng minh.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Quy luật không lặp lại | Cầu thang của $e$: $2,4,6,8$ xen giữa các số $1$ | Thấy $e$ không là phân số, cũng không là căn số |
| Những tầng chắc chắn | Đo cả hai đầu của tấm danh thiếp | Biết nên tin những tầng nào |
| Đoạn đầu không chứng minh được gì | $3,7,15,1$ rồi ba ngả khác nhau | Thận trọng với điều mình đoán |
| Con đường của Lambert | Độ dốc $1$ và cung $\frac\pi4$ | Biết $\pi$ không phải là phân số |
| Các tỉ lệ | Nửa đoạn thẳng thuộc về số $1$ | Biết một ngọn tháp bình thường trông ra sao |
| Tấm bản đồ | Dừng, lặp, hoặc không gì cả | Xếp chỗ cho con số mình gặp |

## Thử nghĩ xem

1. Danh thiếp ghi $2{,}718$. Nếu khách nằm giữa $2{,}718$ và $2{,}719$ thì những tầng nào của $e$ là chắc chắn? (Hai đầu là $[2;1,2,1,1,4,1,12]$ và $[2;1,2,1,1,3,1,\dots]$.)
2. Hãy nghĩ ra một ngọn tháp có quy luật, không dừng và không lặp lại. Ta biết ngay điều gì về con số của nó?
3. Có người đếm được một tỉ tầng liền trong tháp của một con số, tầng nào cũng là $1$. Đó có phải là tỉ số vàng $[1;1,1,1,\dots]$ không?

::: {.answers}
**Lời giải.** 1. Năm tầng đầu, $2,1,2,1,1$. Ở tầng tiếp theo, một đầu là $4$, đầu kia là $3$. 2. Chẳng hạn $[0;1,2,3,4,5,\dots]$. Con số ấy không phải là phân số vì tháp không dừng, và không giải được phương trình bậc hai nào có hệ số nguyên vì tháp không lặp lại. 3. Không thể biết. Tầng kế tiếp có thể là $2$. Ta chỉ biết con số ấy ở sát tỉ số vàng, sát đến cực kỳ.
:::

## Ghi chú lịch sử

**Con trai ông thợ may và đường tròn.** Johann Heinrich Lambert là con một thợ may ở Mulhouse, mười hai tuổi đã phải thôi học để phụ cha may vá. Buổi tối ông tự học các môn khoa học. Năm $1768$, ông trình lên Viện Hàn lâm Berlin một bài báo chứng minh rằng khi $x$ là phân số khác $0$ thì cả $e^x$ lẫn $\tan x$ đều không phải là phân số. Riêng với $e$, Euler đã chứng minh từ năm $1737$. Còn với $\pi$, bài của Lambert là chứng minh chặt chẽ đầu tiên. Từ đó, tháp của vị khách tròn chính thức không có đáy.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Johann Heinrich Lambert", MacTutor History of Mathematics Archive.*

**Một lá thư về may rủi.** Ngày $30$ tháng Một năm $1812$, Gauss viết cho Laplace về các tầng của một con số lấy ngẫu nhiên. Ông nói mình có một lập luận đơn giản cho biết cuối cùng các tỉ lệ sẽ về đâu. Nhưng chúng về đó nhanh hay chậm thì ông không mô tả được. Mãi đến năm $1928$, hơn một thế kỷ sau, nhà toán học Kuzmin mới công bố nghiên cứu đầu tiên về câu hỏi này. Các kỷ lục về $\pi$ thì trẻ hơn: bảng của Gosper ra năm $1977$, và tháng Mười một năm $2025$, M. Frank báo đã tính được $653{,}52$ tỉ tầng. Tầng lớn nhất trong đó là $845\,188\,380\,288$. Luật may rủi có cho phép những gã khổng lồ như thế, chỉ đòi chúng phải hiếm.

*Nguồn: E. W. Weisstein, "Gauss-Kuzmin Distribution" và "Pi Continued Fraction", MathWorld.*
