---
title: Phân số không thể ở lại
form: 2
quote: "Đo hai lần. Cưa một lần. Rồi đi mua thanh khác."
by: "Khắc nung trên cán cưa của bác Ponver"
---

Đến trưa thì mùn cưa quanh cái khung đã dày đến nỗi phải đào con mèo lên. Khung là một hình vuông cạnh $1$ mét, cần một thanh dầm nối từ góc này sang góc đối diện. Oliver cưa, hết phân số này đến phân số khác.

Bác Ponver nói được độ dài ấy phải có tính chất gì, dù không nói được nó bằng bao nhiêu. Đặt bốn khung như thế cạnh nhau như ở Hình 1, sao cho bốn thanh dầm quây thành một vòng. Bốn thanh dài bằng nhau, và ở mỗi góc có hai nửa góc vuông ghép lại. Thế là các thanh dầm quây thành một hình vuông riêng. Hình ấy gồm bốn nửa khung, diện tích là $4\cdot\tfrac12=2$ mét vuông, và thanh dầm là cạnh của nó. Vậy bình phương độ dài thanh dầm bằng $2$.

![Hình 1. Bốn khung, bốn thanh dầm. Hình vuông quây bằng các thanh dầm gồm bốn nửa khung, nên diện tích là 2.](figs/01-vi.svg)

Nếu độ dài là một phân số $\tfrac pq$ thì $p^2$ phải bằng $2q^2$. Điều này thử được mà không tốn gỗ, và Alice ghi những lần thử tốt nhất lên bảng.

| Phân số $\tfrac pq$ | $p^2$ | $2q^2$ | Hiệu |
|---|---:|---:|---:|
| $\tfrac{7}{5}$ | 49 | 50 | $-1$ |
| $\tfrac{17}{12}$ | 289 | 288 | $1$ |
| $\tfrac{41}{29}$ | 1681 | 1682 | $-1$ |
| $\tfrac{99}{70}$ | 9801 | 9800 | $1$ |

Lần nào cũng chỉ lệch một! Thiếu, thừa, thiếu, thừa. Gần đích đến thế thì ai nỡ dừng. Oliver tin chắc phân số đúng đang nằm đợi trong đống gỗ, chỉ sâu hơn một chút. Nhưng phân số thì nhiều vô hạn, và cưa cả đời cũng chưa ngó hết sau lưng từng cái. Làm sao có ngày biết chắc rằng *không cái nào* vừa?

![Hình 2. Những lần thử nhìn qua kính lúp. Chúng tiến lại gần từ cả hai phía, và không cái nào chạm đúng vạch.](figs/02-vi.svg)

## Làm sao tiễn một vị khách?

Giáo sư Abel biết một cách không cần đến cưa. Ông học được cách ấy ngay bên bàn ăn nhà mình, vào buổi tối có người bước vào và tự xưng là số tự nhiên lớn nhất.

Có thể cãi nhau với vị khách như vậy hàng giờ. Cũng có thể cư xử lịch sự. Mời ngài ngồi. Ngài là số tự nhiên lớn nhất, được, chúng tôi xin coi đó là điều đã cho, và xin gọi ngài là $N$. Vậy thì không có số tự nhiên nào lớn hơn $N$. Nhưng xin phép cộng thêm $1$ vào ngài, vì số tự nhiên nào cũng cộng thêm $1$ được. Thế là có $N+1$, và số ấy lớn hơn $N$. Chẳng ai cãi vị khách câu nào. Người ta chỉ mời khách giữ đúng lời mình đã nói, mà khách không giữ nổi.

::: {.verse}
**Số lớn nhất**

| Có một số vào nhà,
| Ngồi xuống, uống chén trà.
| "Ta là số lớn nhất,
| Chẳng ai hơn được ta."
|
| "Thế ngài cộng thêm một?"
| Khách ngẫm nghĩ hồi lâu,
| Đội mũ lên, đứng dậy,
| Rồi đi chẳng ngoái đầu.
:::

Đó là **chứng minh phản chứng**. Muốn chứng tỏ một điều không đúng, hãy mời nó vào. Coi như nó đúng, rồi dựng tiếp lên trên bằng những bước đúng luật như mọi khi, cho đến lúc gặp một điều vô lý, còn gọi là **mâu thuẫn**. Khi ấy khách phải ra về.

Vì sao làm thế không phải là ăn gian? Trông thì giống mẹo, vì ta bắt đầu bằng một điều mà chính ta không tin. Nhưng hãy nhớ một quy tắc của logic hứa điều gì. Từ những câu đúng, các bước đúng luật chỉ dẫn đến những câu đúng. Nếu các bước đúng luật dẫn đến một câu sai thì lúc đầu phải có gì đó không đúng. Đá và các bước thì xưa nay ta vẫn tin. Chỉ có vị khách là mới đến, nên khách phải ra về.

![Hình 3. Bước đúng luật thì đưa cái đúng lên cao. Nếu trên đỉnh là điều vô lý thì thứ mới đặt ở dưới cùng đã sai.](figs/03-vi.svg)

## Một vị khách nhỏ trước đã

Mọi người thử với một vị khách nhỏ, tự xưng là số vừa chẵn vừa lẻ. Theo định nghĩa ở 3.2, khách là $n=2k$, mà cũng là $n=2j+1$, với $k$ và $j$ là số nguyên. Khi đó $2k=2j+1$, nên $2k-2j=1$, nên $k-j=\tfrac12$. Nhưng hiệu của hai số nguyên là số nguyên, còn $\tfrac12$ thì không. Vô lý! Vậy **không có số nguyên nào vừa chẵn vừa lẻ**. Bác Ponver khắc nung câu ấy vào một tấm ván nhỏ rồi bỏ túi, vì biết đâu có lúc cần.

## Vị khách có hai tầng

Rồi Oliver bỏ cưa xuống, và mọi người kê ghế mời phân số. Khách không nhất thiết phải là $\tfrac75$ hay một phân số nào gọi tên được. Khách là phân số bất kỳ mà người ta bảo rằng bình phương bằng $2$. Ta gọi khách là $\tfrac pq$, trong đó $p$ và $q$ là hai số nguyên dương. Tầng trên là tử số $p$, tầng dưới là mẫu số $q$.

Có một điều được phép đòi hỏi ở vị khách này. Phân số nào cũng rút gọn được, $\tfrac{42}{30}=\tfrac{21}{15}=\tfrac75$, cho đến khi tử số và mẫu số không còn ước chung nào ngoài $1$. Việc rút gọn phải có lúc dừng, vì mỗi bước hai số đều nhỏ đi mà không thể xuống dưới $1$. Giá trị thì vẫn như cũ. Vì thế ta mời khách vào ở dạng **phân số tối giản**. Đặc biệt, $p$ và $q$ *không cùng chẵn*, nếu không thì còn rút gọn cho $2$ được nữa.

Nào, mời ngài ngồi, và xin ngài kể đôi điều về mình.

| Bước | Suy ra điều gì | Nằm trên |
|---:|---|---|
| 1 | $p$ và $q$ không cùng chẵn | phân số tối giản |
| 2 | $p^2=2q^2$, vậy $p^2$ chẵn | bình phương của khách bằng $2$ |
| 3 | $p$ chẵn, vậy $p=2k$ | bước 2 và định lý ở 3.3 |
| 4 | $p^2=2k\cdot2k=4k^2$, nên $4k^2=2q^2$, vậy $q^2=2k^2$ chẵn | bước 2 và bước 3 |
| 5 | $q$ chẵn | bước 4 và định lý ở 3.3 |
| 6 | $p$ và $q$ cùng chẵn | bước 3 và bước 5 |

Bạn đọc bước 6 rồi đọc lại bước 1. Lúc vào khách nói rằng hai tầng của mình không cùng chẵn, vậy mà giờ chính khách lại kể rằng chúng cùng chẵn. Không thể cả hai. Khách cầm lấy mũ. **Không có phân số nào mà bình phương bằng $2$.**

![Hình 4. Từ vị khách có hai con đường đi ra, và chúng gặp nhau ở một điều vô lý.](figs/04-vi.svg)

Oliver nhẩm đếm. Mới xong một phân số, cậu nói, vậy còn lại bao nhiêu? Không còn cái nào. Hãy tìm xem chỗ nào ta đã dùng đến việc khách là phân số *nào*. Không có chỗ nào cả. Bất cứ phân số nào đến gõ cửa và nói "bình phương của tôi bằng $2$" thì sáu bước này đều đang đợi sẵn. Tấm bảng chỉ loại được bốn phân số, còn cái ghế loại được tất cả, kể cả những phân số dài một triệu chữ số.

## Thế còn căn bậc hai của 4?

Oliver khoái chí, muốn tiễn thêm khách nữa. Cậu lấy căn bậc hai của $4$ và chỉ thay mỗi con số.

> Cho $\tfrac pq$ là phân số tối giản có bình phương bằng $4$. Khi đó $p^2=4q^2$, vậy $p^2$ chẵn, vậy $p$ chẵn, và $p=2k$. Khi đó $4k^2=4q^2$, vậy $q^2=k^2$. Vậy $q$ cũng chẵn. Vô lý! Vậy căn bậc hai của $4$ không phải là phân số.

Trước khi đọc tiếp, bạn hãy tìm tấm ván không nằm trên cái gì. Chắc chắn có chỗ sai, vì $\tfrac21$ là một phân số, và bình phương của nó bằng $4$.

Mấy câu đầu đều vững. Ở bước 4 lần trước ta có $q^2=2k^2$, và chính số $2$ trong đó làm cho $q^2$ chẵn. Lần này là $q^2=k^2$, câu ấy chỉ nói rằng $q$ và $k$ bằng nhau. Nhìn vào đó không ai biết được $q$ có chẵn hay không. Câu "vậy $q$ cũng chẵn" là câu chép lại, bên dưới chẳng có gì đỡ. Với $\tfrac21$ thì $q$ là $1$, lẻ đến không thể lẻ hơn. Một chứng minh càng đáng giá khi ta biết nó sẽ dừng ở chỗ nào nếu thay con số khác vào.

![Hình 5. Cùng những bước ấy cho số 2 và cho số 4, đọc từ dưới lên. Với số 4 có một tấm ván không nằm trên cái gì.](figs/05-vi.svg)

## Khi nào thì kê ghế?

Cách mời khách hợp với những điều cần chứng minh thuộc loại "*không có*", "không bao giờ", hay "không có chỗ kết thúc". Trong một điều như vậy chẳng có gì để mà dựng. Nhưng hễ mời điều ngược lại vào nhà thì ta có thứ để đem ra tính.

Ở 3.3, ta chỉ xuất phát từ "không Q" và phải đi đến "không P". Còn ở đây, ta dùng cả P lẫn "không Q", và gặp mâu thuẫn *nào* cũng được. Ta có nhiều thứ để dùng hơn, nhưng không biết trước sẽ gặp mâu thuẫn ở chỗ nào.

Sau lưng ghế có sơn một lời dặn. Nếu suốt buổi khách không nói câu nào thì chẳng cần mời khách. Đây là một chứng minh như thế. "Cho $n$ lẻ, và giả sử $n+1$ không chẵn. Vì $n=2k+1$ nên $n+1=2(k+1)$, mà số này chẵn. Vô lý!" Vị khách ở đây là câu "$n+1$ không chẵn", và chẳng ai dùng đến khách cả. Bỏ những lời về khách đi thì còn lại một chứng minh trực tiếp, vừa ngắn hơn vừa rõ hơn.

Còn cái khung thì sao? Hai góc vẫn ở đó, và đoạn đường giữa chúng vẫn có độ dài, dù có phân số nào vừa hay không. Bác Ponver đặt một thanh dầm dài lên khung, rạch một vạch ở mỗi góc, rồi cưa theo vạch. Độ dài ấy viết là $\sqrt2$, và được gọi là **số vô tỉ**, nghĩa là không viết được thành phân số.

## Con đường đã đi

![Hình 6. Định lý nằm trên cái gì. Vị khách đứng ở dưới cùng, và chỉ có vị khách là thứ bỏ đi được.](figs/06-vi.svg)

Cái khung không còn lung lay. Chiều tối, mọi người khiêng ghế vào nhà, và giáo sư Abel ghi cuộc viếng thăm vào sổ khách của ông:

::: {.verse}
**Vị khách lịch sự**

| Mời ngài cứ việc ngồi chơi,
| Tử và mẫu số, xin mời kể ra.
| "Tử tôi là chẵn thôi mà,
| Mẫu tôi cũng chẵn." "Thật là lạ ghê!
| Lúc vào tối giản, ngài thề,
| Cả hai cùng chẵn?" Khách về lặng im.
:::

Đoạn cầu tiếp theo phải lát $n$ hàng, và mỗi hàng có số ván nhiều hơn số hàng một tấm. Ván giao thành từng bó hai tấm. Bác Ponver không nói $n$ bằng bao nhiêu, vì bác quên hỏi. Nếu $n$ chẵn thì Alice biết phải làm gì. Nếu $n$ lẻ thì Oliver biết phải làm gì. Nhưng không ai biết $n$ là chẵn hay lẻ. Không biết mình đang ở trên đường nào thì có dựng cầu được không?

## Bí mật toán học

> **Chứng minh phản chứng.** Muốn chứng minh mệnh đề S, ta giả sử "không S". Đi tiếp bằng những bước được phép cho đến khi gặp mâu thuẫn, tức là một mệnh đề cùng với phủ định của chính nó. Khi đó "không S" sai, và S đúng.
>
> **Định lý.** Không có số hữu tỉ $r$ nào thỏa mãn $r^2=2$. Nói cách khác, $\sqrt2$ là số vô tỉ.

Cách đọc: **số hữu tỉ** là phân số $\tfrac pq$ của hai số nguyên, với $q\neq0$. Phân số âm có cùng bình phương với phân số dương tương ứng, còn $0$ thì có bình phương bằng $0$, nên chỉ mời khách dương là đủ. Chứng minh dùng định lý "nếu $n^2$ chẵn thì $n$ chẵn" hai lần, một lần cho $p$ và một lần cho $q$.

Có một điều lấy từ Chương 1: một mệnh đề thì hoặc đúng hoặc sai, không bao giờ cả hai. Vì thế khi "không S" sai thì S phải đúng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chứng minh phản chứng | Vị khách được hỏi chuyện lịch sự | Chứng tỏ rằng một thứ không tồn tại |
| Vì sao không gian | Dưới đúng thì trên chỉ có thể đúng | Biết rằng lỗi tại khách, không tại đá |
| Không vừa chẵn vừa lẻ | Vị khách nhỏ và số $\tfrac12$ | Đi từ "lẻ" sang "không chẵn" |
| Phân số tối giản | Vị khách không rút gọn được nữa | Biết rằng $p$ và $q$ không cùng chẵn |
| Số vô tỉ | Vết rạch mà không phân số nào rơi đúng vào | Gọi tên một độ dài không phải phân số |
| Thử với số 4 | Tấm ván không nằm trên cái gì | Thấy chứng minh thật sự dựa vào câu nào |

## Thử nghĩ xem

1. Phân số $\tfrac{99}{70}$ bước vào và nói rằng bình phương của mình bằng $2$. Đến bước nào trong sáu bước thì vị khách ấy phải ra về?
2. Hãy chứng minh rằng không có phân số dương nhỏ nhất. Cứ mời một phân số như vậy vào xem sao.
3. Số $1+\sqrt2$ có thể là phân số không?

::: {.answers}
**Lời giải.** 1. Ở bước 2. Bước ấy nói $p^2=2q^2$, nhưng $9801$ không bằng $9800$. Vị khách đã nói dối ngay ngoài cửa. 2. Giả sử $r$ là phân số dương nhỏ nhất. Khi đó $\tfrac r2$ cũng là phân số dương, mà lại nhỏ hơn $r$. Đó là một mâu thuẫn. 3. Không. Giả sử $1+\sqrt2=\tfrac pq$. Khi đó $\sqrt2=\tfrac pq-1=\tfrac{p-q}q$ cũng là phân số, mà ta vừa thấy điều đó không thể có.
:::

## Ghi chú lịch sử

**Đường chéo trên đất sét.** Đại học Yale giữ một tấm đất sét nhỏ của xứ Babylon, mang số hiệu YBC 7289. Tấm ấy rộng khoảng $8$ xentimét, được viết trong khoảng từ năm 1800 đến năm 1600 trước Công nguyên. Trên đó có một hình vuông với hai đường chéo. Cạnh được ghi là $30$. Dọc theo đường chéo có số $1;24,51,10$, viết theo lối đếm hệ sáu mươi của người Babylon, tức là khoảng $1{,}41421296$. Giá trị đúng bắt đầu bằng $1{,}41421356$. Số ấy sát hơn hẳn mọi lần thử của Oliver, và nó vẫn là một phân số.

*Nguồn: Bill Casselman, "YBC 7289", Đại học British Columbia.*

**Ai chết đuối, và vì chuyện gì?** Người ta hay kể rằng Hippasus, một môn đệ của Pythagoras, bị dìm chết vì đã để lộ chuyện có những độ dài không phải là phân số. Các văn bản cổ thì nói ít hơn thế. Trong sách của Iamblichus, Hippasus chết ngoài biển vì đã công bố cách dựng khối mười hai mặt trong một quả cầu. Còn người để lộ chuyện số vô tỉ thì ở đó không được nêu tên. Theo một bản, người ấy bị đuổi đi và được đắp cho một nấm mộ, như thể đã chết. Theo một bản khác, người ấy chết đuối. Về sau hai câu chuyện mới nhập làm một.

*Nguồn: "Pythagoreanism", Stanford Encyclopedia of Philosophy.*
