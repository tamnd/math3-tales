---
title: Một người nói thay cả phường
form: 2
quote: "Tôi chỉ viết điều tôi biết chắc. Mấy người kia ở nhà khác thì đâu phải lỗi tại tôi?"
by: "Người quét ống khói, tay còn dính sơn"
---

Cả một phường không thể cùng nói một lúc. Người ta đã thử rồi, và sau đó phải thay mấy tấm kính cửa sổ.

Vì thế thứ Sáu ấy, bốn phường làm như mọi phường trên đời vẫn làm: cử một người cầm hộp sơn đi. Đến mười một giờ, bốn lá cờ đã treo ngoài quảng trường, và phường nào cũng ra đứng sau lá cờ của mình xem trông thế nào. Phường của các nhà số $3$, $7$ và $11$ giao cây cọ cho người quét ống khói. Trên cờ của họ có dòng chữ in to tướng: *CHÚNG TÔI Ở NHÀ SỐ 7*.

Câu ấy đúng, mà chữ viết cũng đẹp. Anh thợ may ở nhà số $3$ và bà chăn ngỗng ở nhà số $11$ đứng dưới lá cờ, chẳng biết nên nhìn đi đâu.

## Thị trấn nhìn từ trên cao

Lúc đầu Alice và Oliver chưa thấy chuyện ấy. Hai bạn đang theo giáo sư Abel leo con đường mòn lên vách đá. Từ trên đó nhìn xuống, con ngõ mảnh như sợi chỉ, chẳng còn nhận ra ai với ai. Ngoài quảng trường chỉ có bốn đốm màu.

Vậy mình đang nhìn thấy cái gì đây? Một tập hợp mười ba người ư? Từ trên này có thấy mười ba cái gì đâu. Đó là một tập hợp có bốn thứ, và mỗi thứ là cả một phường. Tập hợp mà mỗi phần tử là một lớp tương đương gọi là **tập thương**. Chữ "thương" lấy từ phép chia. Chia mười hai quả trứng vào những hộp bốn quả thì thương là số hộp. Ở đây ta chia một tập hợp thành các lớp, và thương là tập hợp các lớp ấy. Vì thế người ta cũng viết nó như một phép chia: $A/{\sim}$, với tập hợp $A$ và quan hệ $\sim$. Nhiều người tưởng nhầm rằng đó là một nhóm người ít hơn, chắc là bốn ông trưởng phường. Nhưng trong tập thương không phần tử nào là một người cả. Người thợ bánh thuộc $A$, còn $[1]=\{1;\ 5;\ 9\}$ thuộc $A/{\sim}$.

![Hình 1. Bên trên là mười ba người. Bên dưới là tập thương với bốn phần tử. Mỗi mũi tên đi từ một người đến phường của người ấy.](figs/01-vi.svg)

Từ mỗi người có một mũi tên đi đến phường của mình. Hàm này gọi là **ánh xạ thương**, nó đưa $a$ đến $[a]$. Phường nào cũng có mũi tên đi tới, vì không lớp nào rỗng. Và hai người đến cùng một phường khi và chỉ khi họ đi với nhau.

## Biết hỏi ai bây giờ?

Lúc ba người xuống đến nơi, người quét ống khói vẫn còn đang phân trần. Người ta bảo ông viết một điều gì đó về phường. Ông chọn một người trong phường, như ai cũng làm thế, hỏi người ấy một câu, rồi viết câu trả lời lên cờ. Người ấy là chính ông. Giá mà anh thợ may cầm cọ thì bây giờ trên cờ đã là số $3$.

Chỗ nguy hiểm là ở đó. Muốn nói một điều về cả lớp, ta chọn ra một người trong lớp rồi hỏi. Nếu câu trả lời tùy vào việc ta chọn ai thì đó là câu trả lời của người ấy, chưa phải của phường. Ông thị trưởng cho rằng chỉ còn cách đừng nói gì về phường nữa. Nhưng đâu phải câu hỏi nào cũng hỏng.

| Câu hỏi | Nhà số 3 | Nhà số 7 | Nhà số 11 | Chung một câu trả lời? |
| --- | --- | --- | --- | --- |
| Số nhà là mấy? | 3 | 7 | 11 | không |
| Số nhà chẵn hay lẻ? | lẻ | lẻ | lẻ | có |
| Số nhà chia cho 3 dư mấy? | 0 | 1 | 2 | không |
| Số nhà chia cho 4 dư mấy? | 3 | 3 | 3 | có |

![Hình 2. Hai câu hỏi cho cùng một phường. Bên trái, cả ba người trả lời như nhau, và phường có một câu trả lời. Bên phải có ba câu trả lời khác nhau, nên phường không có câu nào.](figs/02-vi.svg)

Một phường trả lời giống nhau thì chưa đủ, ba phường kia cũng phải thế nữa. Với câu "chẵn hay lẻ" thì có một lý do dùng được cho tất cả. Trong một phường, ta đi từ cửa này sang cửa kia bằng những bước dài $4$ nhà, mà $4$ là số chẵn. Ai xuất phát từ số lẻ thì chỉ gặp toàn số lẻ. Với số dư khi chia cho $3$ thì bước ấy chẳng giúp được gì: đi từ $3$ sang $7$, số dư đã đổi từ $0$ thành $1$.

Một quy tắc cho các lớp gọi là **xác định tốt** nếu câu trả lời không phụ thuộc vào việc ta hỏi ai trong lớp. Nói cách khác: hễ $a\sim b$ thì câu trả lời cho $a$ và cho $b$ như nhau. Chỉ cần có thế. Được như thế thì mỗi lớp có đúng một câu trả lời. Có một, vì lớp nào cũng có người để hỏi, và không có câu thứ hai, vì ai cũng nói như nhau.

::: {.verse}
**Hỏi cả phường**

| Hỏi nhà, anh đáp: số ba,
| Mỗi người một số, biết là viết chi?
| Đổi sang chẵn lẻ, tức thì
| Cả ba đều lẻ, còn gì nữa đâu.
| Câu này viết được, bền lâu,
| Cả phường đứng dưới ngẩng đầu mà trông.
:::

## Mười giờ và bốn tiếng nữa

Có thể đem các phường ra mà tính toán không? Người thợ đồng hồ chẳng thấy có gì khó, vì ngày nào ông cũng làm thế. Ai đi ngủ lúc mười giờ và ngủ bốn tiếng thì hai giờ dậy. Chẳng ai hỏi là mười giờ của hôm nào. Số $10$ trên mặt đồng hồ thay cho cả một lớp, gồm mọi giờ có cùng số dư với $10$ khi chia cho $12$, và cộng thêm $4$ thì lần nào kim cũng chỉ số $2$.

Với bốn phường thì trước hết phải tưởng tượng con ngõ kéo dài mãi về cả hai đầu, không có nhà cuối cùng, vì cộng một lúc là ra khỏi thị trấn ngay. Vậy bây giờ ta có mọi số nguyên, mà vẫn chỉ bốn lớp: $[0]$, $[1]$, $[2]$ và $[3]$. Tập thương này gọi là $\mathbb{Z}_4$. Giả sử muốn cộng $[1]$ với $[2]$. Ta lấy trong mỗi lớp một số, cộng hai số lại, rồi xem tổng thuộc lớp nào. Ba người làm thử với ba cặp số khác nhau:

| Hai số | Tổng | Lớp của tổng | Tích | Lớp của tích |
| --- | --- | --- | --- | --- |
| 1 và 2 | 3 | [3] | 2 | [2] |
| 5 và 6 | 11 | [3] | 30 | [2] |
| 9 và 10 | 19 | [3] | 90 | [2] |

Tổng thì khác nhau, mà lớp của tổng thì như nhau. Ba lần đúng chưa phải là chứng minh, nhưng ở đây có thể nhìn ra cái gì đứng đằng sau. Khi thay một số bằng một số khác trong cùng lớp, số ấy xê dịch đi một bội của $4$. Cho $a$ thành $a+4k$ và $b$ thành $b+4m$. Khi đó

$$(a+4k)+(b+4m)=(a+b)+4(k+m).$$

Tổng cũng chỉ xê dịch đi một bội của $4$, nên vẫn ở trong lớp của nó. Tích thì cũng không vất vả hơn bao nhiêu, vì trong

$$(a+4k)(b+4m)=ab+4(am+kb+4km)$$

phần nào mới thêm vào cũng có số $4$ đứng trước. Vậy cả hai quy tắc đều xác định tốt, và ta được phép viết $[1]+[2]=[3]$ mà không phải nói mình nghĩ đến những số nào. Thay $4$ bằng $12$, hay bằng một số nguyên $n\geq1$ bất kỳ, thì hai dòng trên vẫn chạy y như vậy.

![Hình 3. Ba phép cộng trên con ngõ kéo dài. Bắt đầu từ số thứ nhất, rồi đi thêm số nhà bằng số thứ hai. Mỗi lần hai số một khác, nhưng lần nào cũng dừng ở một nhà thuộc lớp của 3.](figs/03-vi.svg)

![Hình 4. Mọi tổng và mọi tích của bốn lớp. Nếu chỉ quan tâm đến số dư khi chia cho 4 thì hai cái bảng nhỏ này chứa đủ phép cộng và phép nhân của mọi số nguyên.](figs/04-vi.svg)

## Sổ tiền của bà chăn ngỗng

Bà chăn ngỗng ngồi nghe, rồi bà lấy cuốn sổ tiền của mình ra. Sổ có hai cột, *thu* và *chi*. Bà chỉ biết các số tự nhiên $0$, $1$, $2$ và cứ thế, vì có ai bán được ít hơn $0$ con ngỗng bao giờ đâu. Thứ Hai bà thu $7$ đồng, chi $5$ đồng. Bà ghi ngày ấy bằng cặp $(7;\ 5)$. Thứ Ba là $(2;\ 0)$. Bà coi hai ngày ấy là bằng nhau, vì ngày nào bà cũng lãi hai đồng.

Bà cũng muốn viết "thu trừ chi" cho gọn. Nhưng thứ Tư là $(2;\ 7)$, mà $2-7$ thì không phải là một số có trong sổ của bà. Thế nên bà so hai ngày $(a,b)$ và $(c,d)$ mà không dùng dấu trừ: bà hỏi xem $a+d=b+c$ có đúng không. Với thứ Hai và thứ Ba thì $7+0=5+2$.

Đó có phải là một quan hệ tương đương không? Ngày nào cũng bằng chính nó. Quan hệ này đúng cả hai chiều, vì chỉ cần đổi chỗ hai vế của đẳng thức. Để trả lời câu hỏi thứ ba, bà lấy thêm một ngày nữa, $(3;\ 1)$. Thứ Hai bằng thứ Ba, và thứ Ba bằng ngày mới này:

$$7+0=5+2,\qquad 2+1=0+3.$$

Bây giờ cộng hai vế trái với nhau, và cộng hai vế phải với nhau:

$$7+0+2+1=5+2+0+3.$$

Số $2$ và số $0$ của thứ Ba có mặt ở cả hai vế. Bớt chúng đi thì còn lại $7+1=5+3$. Vậy thứ Hai bằng ngày mới kia. Thay số bằng chữ thì cách làm vẫn thế, nên quan hệ này bắc cầu.

Giờ hãy nhìn một lớp. Bớt ở mỗi cột một đồng thì tiền lãi không đổi. Vậy từ thứ Hai ta đi xuống dần được: $(7;\ 5)$, $(6;\ 4)$, $(5;\ 3)$, $(4;\ 2)$, $(3;\ 1)$, $(2;\ 0)$. Đến đây thì hết, vì một cột đã cạn. Mọi ngày trong lớp này đều nói "hơn hai đồng", và để nói điều ấy bà đã có số $2$. Từ thứ Tư đi xuống thì đến $(0;\ 5)$. Mọi ngày trong lớp ấy đều nói "hụt năm đồng", mà để nói điều này thì bà chưa có số nào.

Nhưng bà đã có cái lớp. Vậy ta lấy luôn cả lớp ấy làm số mới, và gọi nó là $-5$. Với lớp nào cũng làm được như thế. **Mỗi số nguyên, kể cả số âm, là một lớp gồm những cặp số tự nhiên.** Phép cộng cũng xác định tốt. Ta cộng theo từng cột, và tiền lãi cũng được cộng theo. Nếu thay một ngày bởi một ngày tương đương thì tiền lãi vẫn như trước, nên tổng mới tương đương với tổng cũ.

![Hình 5. Mỗi chấm là một ngày với hai cột thu và chi. Những ngày trên cùng một đường chéo là những ngày bằng nhau về tiền lãi, và cả đường chéo ấy là một số nguyên.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Cái gì dựa vào cái gì. Câu hỏi thì hỏi một người, và câu trả lời chỉ thuộc về cả lớp khi ai trong lớp cũng trả lời như thế. Trong tổng và tích, phần thêm vào luôn có thừa số 4, nên lớp vẫn như cũ.](figs/06-vi.svg)

::: {.verse}
**Mười giờ thêm bốn**

| Mười giờ tắt ngọn đèn rồi,
| Ngủ liền bốn tiếng, kim ngồi số hai.
| Hôm nay cũng vậy, ngày mai,
| Cứ mười thêm bốn, chẳng sai bao giờ.
| Hỏi ngày, hỏi tháng, làm ngơ:
| Hai kim chỉ biết có giờ, thế thôi.
:::

Đến chiều, người quét ống khói sơn lại lá cờ, và lần này ông hỏi đủ cả ba người rồi mới viết. Trên cờ bây giờ là: *CHIA CHÚNG TÔI CHO 4 THÌ CÒN DƯ 3*. Câu ấy đúng cho cả phường, và nghe hơi giống một lời hăm dọa.

Thế là dân thị trấn đã được phân loại. Trong một phường, chẳng ai hơn ai. Nhưng Chủ nhật này có đám rước, mà đã là đám rước thì phải có người đi trước. Nếu một quy tắc không làm cho người ta ngang nhau, mà đặt người này trước người kia, thì sao?

## Bí mật toán học

> **Tập thương.** Với quan hệ tương đương $\sim$ trên $A$, tập thương $A/{\sim}$ là tập hợp tất cả các lớp tương đương. Ánh xạ thương $q(a)=[a]$ đi tới mọi lớp, và $q(a)=q(b)$ khi và chỉ khi $a\sim b$.
>
> **Xác định tốt.** Cho $g$ là một hàm trên $A$ sao cho $g(a)=g(b)$ mỗi khi $a\sim b$. Khi đó có đúng một hàm $f$ trên $A/{\sim}$ với $f([a])=g(a)$ cho mỗi $a\in A$.
>
> **Tính modulo $n$.** $\mathbb{Z}_n$ có $n$ phần tử $[0],[1],\dots,[n-1]$. Các quy tắc $[a]+[b]=[a+b]$ và $[a]\cdot[b]=[ab]$ xác định tốt.
>
> **Số nguyên làm từ các cặp.** Với các số tự nhiên, cho $(a,b)\sim(c,d)$ nghĩa là $a+d=b+c$. Mỗi lớp của quan hệ này là một số nguyên, và lớp của $(a,b)$ thay cho $a-b$.

Đọc $A/{\sim}$ là "$A$ chia theo quan hệ $\sim$". Trong phần thứ hai, $g$ là một câu ta hỏi từng người, chẳng hạn "chẵn hay lẻ?", còn $f$ là câu trả lời của cả phường. Người quét ống khói trả lời $g(7)=\text{lẻ}$, nên phường của ông trả lời $f([7])=\text{lẻ}$. Chữ $\mathbb{Z}$ chỉ tập hợp tất cả các số nguyên.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
| --- | --- | --- |
| Tập thương | Bốn đốm màu nhìn từ vách đá | Coi cả một lớp là một thứ |
| Ánh xạ thương | Mũi tên từ mỗi người đến phường của mình | Cố ý bỏ qua những chỗ khác nhau |
| Không xác định tốt | *CHÚNG TÔI Ở NHÀ SỐ 7* | Nhận ra quy tắc tùy vào người được hỏi |
| Xác định tốt | Hỏi ai trong phường cũng nghe một câu | Làm ra hàm trên các lớp |
| Cộng modulo $n$ | Mười giờ thêm bốn tiếng | Tính với số dư |
| Số nguyên làm từ các cặp | Cuốn sổ tiền hai cột | Làm ra $-5$ từ $0,1,2,\dots$ |

## Thử nghĩ xem

1. Tính $[5]+[9]$ và $[5]\cdot[9]$ trên mặt đồng hồ, tức là trong $\mathbb{Z}_{12}$. Viết mỗi kết quả bằng một số từ $0$ đến $11$.
2. Lấy sáu lớp modulo $6$ và câu hỏi "chia cho $3$ dư mấy?" Câu này có xác định tốt không? Còn "chia cho $4$ dư mấy?"
3. Cặp có số $0$ nào ở cùng lớp với $(2;\ 7)$, cặp nào cùng lớp với $(9;\ 12)$? Hãy cộng hai ngày $(7;\ 5)$ và $(2;\ 7)$ theo từng cột. Rồi cộng $(2;\ 0)$ và $(0;\ 5)$. Hai tổng ấy có phải hai ngày bằng nhau không?

::: {.answers}
**Lời giải.** 1. $5+9=14$, vậy $[5]+[9]=[2]$. $5\cdot9=45=3\cdot12+9$, vậy $[5]\cdot[9]=[9]$. 2. Chia cho $3$ thì có: hai số cùng lớp hơn kém nhau một bội của $6$, và đó cũng là bội của $3$. Chia cho $4$ thì không: $0$ và $6$ cùng lớp, nhưng $0$ dư $0$ còn $6$ dư $2$. 3. $(2;\ 7)$ cùng lớp với $(0;\ 5)$, còn $(9;\ 12)$ cùng lớp với $(0;\ 3)$. Tổng thứ nhất là $(9;\ 12)$, tổng thứ hai là $(2;\ 5)$. Đó là hai ngày bằng nhau, vì $9+5=12+2$.
:::

## Ghi chú lịch sử

**Cộng tử với tử, mẫu với mẫu.** Năm 1816, nhà địa chất John Farey gửi bốn đoạn văn đến tạp chí Philosophical Magazine. Hãy ghi mọi phân số tối giản từ $0$ đến $1$ có mẫu không quá một số cho trước, xếp từ bé đến lớn. Lấy ba phân số đứng liền nhau, chẳng hạn $\frac13$, $\frac25$ và $\frac12$. Phân số ở giữa làm ra được từ hai phân số kia: cộng hai tử, $1+1=2$, và cộng hai mẫu, $3+2=5$. Farey hỏi có ai chứng minh được không, và Cauchy đã chứng minh. Phải có chữ "tối giản". Thay $\frac12$ bằng $\frac24$ thì quy tắc ấy cho ra $\frac37$, nên với phân số nó không xác định tốt. Haros đã tả một danh sách như thế từ năm 1802.

*Nguồn: J. J. O'Connor và E. F. Robertson, "John Farey", MacTutor History of Mathematics Archive.*

**Một chữ, hai cách viết.** Với máy tính, chữ Å có thể là một ký hiệu, cũng có thể là chữ A rồi đến một ký hiệu cho cái vòng nhỏ ở trên. Nhìn thì như nhau, mà so từng bit thì khác nhau. Chuẩn Unicode xếp những đoạn văn bản như thế vào cùng một lớp và gọi chúng là tương đương chính tắc. Chuẩn ấy viết rằng chương trình nào so sánh chữ thì phải tôn trọng sự tương đương này, nếu không sẽ sinh chuyện. Vì vậy trong chuẩn có những quy tắc đưa mỗi đoạn văn bản về một đại diện đã thống nhất của lớp.

*Nguồn: Unicode Standard Annex 15, "Unicode Normalization Forms".*
