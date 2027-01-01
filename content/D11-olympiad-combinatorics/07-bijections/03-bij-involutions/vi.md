---
title: Ai nhảy một mình?
form: 2
quote: "Ban nhạc chơi miễn phí. Chỉ khoảng lặng giữa hai bài mới tốn một đồng xu."
by: "Bảng thông báo bên sàn nhảy"
---

Ban nhạc trong Phòng gương có ba người. Nhìn vào gương thì tưởng cả một dàn nhạc, còn nghe thì vẫn là ba người. Dù vậy ai cũng muốn nhảy, và tối ấy cô lau gương cất cây lau nhà đi để lo chuyện tiền nong. Cô nghĩ ra một luật rất công bằng, chỉ có điều làm theo thì vất vả vô cùng.

Có bốn người sẵn sàng nhảy: Alice, Oliver, giáo sư Abel và chính cô lau gương. Mỗi đội có nhiều nhất hai người. Mỗi đội có thể lập được ứng với một tấm thẻ, kể cả đội không có ai, vì cô lau gương đã đếm thì không bỏ sót thứ gì. Lúc đầu trong xô có sẵn hai mươi đồng xu, để có tiền mà trả. Luật như sau:

| Tấm thẻ | Phải làm gì |
|---|---|
| Đội có số người chẵn, tức là 0 hoặc 2 | bỏ một đồng xu vào xô |
| Đội có số người lẻ, tức là 1 | lấy một đồng xu trong xô ra |

**Khi tất cả các thẻ đã xong phần mình, trong xô có thêm bao nhiêu đồng xu so với lúc đầu, và những thẻ nào đã mang chúng đến?**

![Hình 1. Mười một tấm thẻ. A là Alice, O là Oliver, G là giáo sư, C là cô lau gương. Khung đậm nghĩa là thẻ ấy phải nộp xu.](figs/01-vi.svg)

Thẻ trống được tính là chẵn, vì 0 bằng hai lần 0. Có một thẻ trống, bốn thẻ một người, sáu thẻ hai người. Vậy nửa đầu của câu hỏi chỉ là một phép tính nhỏ: $1-4+6=3$. Nửa sau mới hay. Có bảy đồng xu đi vào và bốn đồng đi ra. Liệu có chỉ ra được ba tấm thẻ có xu nằm lại không? Bạn hãy cắt mười một mảnh giấy, viết các chữ cái lên, rồi thử ghép mỗi thẻ nộp xu với một thẻ nhận xu, sao cho còn thừa ít thẻ nhất.

## Người cao hơn bước ra

Oliver thì muốn bỏ luôn cái xô. Theo cậu, nếu một thẻ nộp xu gặp được một thẻ nhận xu thì cứ trao thẳng tận tay. Cậu có sẵn cả cách ghép: trong mỗi đội hai người, người cao hơn bước ra khỏi sàn, và đội ấy đến gặp thẻ của người ở lại. Ai cao hơn ai thì nhìn là biết. Giáo sư mỗi tối va đầu vào đèn hai lần, kế đến là cô lau gương, rồi Oliver, còn Alice thấp nhất.

Với thẻ đầu tiên, mọi việc trôi chảy. Đội Alice và Oliver đến gặp thẻ của Alice, vì Oliver cao hơn. Đội Alice và cô lau gương cũng đến đó. Rồi đến lượt đội Alice và giáo sư.

![Hình 2. Cách ghép của Oliver. Ba đội cùng tìm đến thẻ của Alice, hai đội đến thẻ của Oliver, một đội đến thẻ của cô lau gương, còn thẻ của giáo sư thì không ai đến.](figs/02-vi.svg)

Ba tấm thẻ nộp xu đứng trước một tấm thẻ nhỏ chỉ chìa ra một bàn tay, còn giáo sư thì chẳng ai mời. Cách ghép này cho biết đường từ đội hai người sang đội một người. Nhưng bạn thử đi ngược lại, từ thẻ của Alice, và hỏi ai sẽ vào đứng cùng cô. Oliver, giáo sư và cô lau gương đều giơ tay. Có lối đi mà không có lối về.

## Có hay không có Alice

Cô bé Alice cầm đúng mười một tấm thẻ ấy và chỉ hỏi mỗi thẻ một câu: trên thẻ có tên Alice không? Nếu có thì bỏ tên cô đi. Nếu không thì thêm tên cô vào.

Thẻ của riêng Oliver biến thành thẻ của Alice và Oliver. Còn thẻ của Alice và Oliver biến thành thẻ của riêng Oliver. Vậy hai thẻ này là một cặp, từ thẻ này là ra thẻ kia.

::: {.verse}
**Có và không**

| Có Alice thì bớt,
| Chưa có thì thêm vào.
| Làm hai lần liên tiếp,
| Thẻ chẳng khác chút nào.
|
| Bên nộp gặp bên nhận,
| Xu trao tay liền tay.
| Còn ba đội lẻ bạn,
| Ba đồng vào xô này.
:::

![Hình 3. Cả mười một tấm thẻ sau câu hỏi của Alice. Bốn đường nối bốn cặp. Ba tấm thẻ còn lại cần một thẻ ba người, mà thẻ ấy không có.](figs/03-vi.svg)

| Không có Alice | Có Alice | Đồng xu đi đâu |
|---|---|---|
| không có ai | Alice | trao tận tay |
| Oliver | Alice và Oliver | trao tận tay |
| giáo sư | Alice và giáo sư | trao tận tay |
| cô lau gương | Alice và cô lau gương | trao tận tay |
| Oliver và giáo sư | không có thẻ này | vào xô |
| Oliver và cô lau gương | không có thẻ này | vào xô |
| giáo sư và cô lau gương | không có thẻ này | vào xô |

Điệu đầu tiên, Alice nhảy với tấm thẻ trống. Bạn nhảy này nhẹ bỗng, và không giẫm lên chân cô lần nào.

Vì sao cách này được, còn cách để người cao hơn bước ra thì không? Oliver đã cho sáu đội đến bốn tấm thẻ. Không quy tắc nào xếp được mỗi đội một thẻ riêng, vì sáu thứ vào bốn chỗ thì phải có chỗ dùng chung. Cậu còn quên hỏi tấm thẻ trống, mà thẻ ấy cũng nộp xu. Alice thì để cả mười một tấm thẻ đi tìm bạn, và thẻ nào không tìm được thì cứ đứng một mình. Câu hỏi của cô có ba tính chất, và cả ba đều cần.

- **Lối đi cũng là lối về.** Bỏ Alice ra rồi lại thêm cô vào thì được đúng tấm thẻ cũ. Vì vậy không thể có hai thẻ cùng tìm đến một thẻ. Một quy tắc làm hai lần liên tiếp thì mọi thứ trở lại như cũ gọi là **phép đối hợp**.
- **Dấu luôn đổi.** Thêm hay bớt một người thì chẵn thành lẻ, lẻ thành chẵn. Vì vậy trong mỗi cặp có một thẻ nộp xu và một thẻ nhận xu, cộng lại được $0$.
- **Biết rõ ai còn thừa.** Nếu thẻ cần tìm không có trong danh sách thì tấm thẻ đứng một mình. Ở đây, đó là những đội hai người không có Alice, vì luật không cho thêm người thứ ba.

Như vậy trong xô chỉ có xu của những thẻ nhảy một mình. Không kể Alice thì còn ba người, và từ ba người lập được ba đội hai người. Số 3 là từ đó mà ra. Nhưng đó là xu của ai? Nếu tất cả các thẻ hỏi tên Oliver thay vì tên Alice thì những đội còn thừa sẽ khác, đó là các đội không có Oliver, và cũng lại là ba đội. Vậy con số 3 thì cố định, còn ba đội nào thừa ra thì tùy vào câu hỏi.

## Khi đội nào cũng được vào

Nếu sàn nhảy rộng hơn thì cái xô sẽ ra sao? Hãy cho phép đội có bao nhiêu người cũng được, từ không có ai cho đến đủ bốn người. Khi ấy có $1+4+6+4+1=16$ tấm thẻ. Bây giờ không thẻ nào bị từ chối. Thẻ nào không có Alice cũng tìm được thẻ y như thế có thêm Alice, và ngược lại.

![Hình 4. Cả mười sáu tấm thẻ khi đội có bao nhiêu người cũng được. Mỗi đường trong tám đường nối một thẻ nộp xu với một thẻ nhận xu.](figs/04-vi.svg)

Không ai phải nhảy một mình, và trong xô vẫn đúng hai mươi đồng như lúc đầu: $1-4+6-4+1=0$. Nếu đặt giới hạn khác thì những thẻ còn thừa cũng khác, nhưng bao giờ cũng cùng một loại: những đội đã đủ số người tối đa mà không có Alice.

| Mỗi đội có nhiều nhất | Tổng số xu | Ai nhảy một mình |
|---:|---|---|
| 0 người | $1$ | thẻ trống |
| 1 người | $1-4=-3$ | ba thẻ một người. Các thẻ này nhận xu, nên trong xô thiếu 3 đồng |
| 2 người | $1-4+6=3$ | ba thẻ hai người |
| 3 người | $1-4+6-4=-1$ | thẻ có mọi người trừ Alice. Thẻ này nhận xu |
| 4 người | $1-4+6-4+1=0$ | không có ai |

Tối thứ bảy có mười hai người đến, và mỗi đội được có tới bốn người. Khi ấy có $1+12+66+220+495=794$ tấm thẻ. Chẳng cần bắt tất cả phải nhảy. Bốn là số chẵn nên những thẻ còn thừa phải nộp xu, và đó là các đội bốn người lập từ mười một người không phải Alice. Số đội ấy là $11\cdot10\cdot9\cdot8\div24=330$. Tính theo đường dài cũng ra như vậy: $1-12+66-220+495=330$.

## Nhìn lại một phép tính cũ

Chương 5 của tập D1, "Thư lạc phong bì", đã đếm người trong những danh sách chồng lên nhau: lấy tất cả các vị khách, trừ những người đội mũ, trừ những người quàng khăn, rồi cộng lại những người có cả hai. Kết quả là số khách không đội mũ cũng không quàng khăn. Đó là **nguyên lý bù trừ**. Nhưng vì sao làm thế lại đúng? Hãy nhìn một vị khách vừa đội mũ vừa quàng khăn. Tên ông nằm trong bốn danh sách: tất cả khách, người đội mũ, người quàng khăn, người có cả hai. Ông được đếm $1-1-1+1=0$ lần. Đó lại là điệu nhảy lúc nãy. Mỗi danh sách đòi một số món đồ: không đòi gì, đòi mũ, đòi khăn, hoặc đòi cả hai. Câu hỏi bây giờ là: danh sách này có đòi mũ không? Khi ấy danh sách "mũ" gặp danh sách "không đòi gì", còn danh sách "cả hai" gặp danh sách "khăn". Trong mỗi cặp, một bên được cộng và một bên bị trừ. Vậy ai có ít nhất một món thì hỏi được về món ấy, nên được đếm 0 lần. Ai không có món nào thì chỉ có tên trong danh sách tất cả khách, nên được đếm một lần.

Vậy dấu hiệu của phương pháp này rất dễ thấy: dấu cộng và dấu trừ thay phiên nhau. Khi ấy hãy tìm một thay đổi nhỏ biến cộng thành trừ, trừ thành cộng, và làm lại lần nữa thì trở về như cũ. Sau đó chỉ cần đếm những gì còn thừa.

Điều mà điệu nhảy không cho biết cũng dễ thấy như vậy. Có người hỏi Alice tất cả có bao nhiêu tấm thẻ. Cái xô không trả lời được. Một cặp thẻ không bỏ vào xô đồng nào, nhưng vẫn là hai tấm thẻ.

![Hình 5. Cùng những tấm thẻ ấy, đếm hai kiểu. Có dấu thì mỗi cặp cho 0, và còn lại 3. Không có dấu thì mỗi cặp cho 2, và tổng là 11.](figs/05-vi.svg)

Cách ghép không làm đổi dấu cũng vô ích. Giả sử trên mỗi thẻ ta đổi chỗ Oliver và giáo sư cho nhau. Khi ấy thẻ của Oliver gặp thẻ của giáo sư. Cả hai cùng chờ nhận xu, mà không bên nào có xu để đưa.

## Con đường đã đi

![Hình 6. Chuyện xảy ra với một tấm thẻ. Chỉ thẻ nào không có bạn trong danh sách mới đến chỗ cái xô.](figs/06-vi.svg)

::: {.verse}
**Điệu nhảy cuối**

| Cộng trừ xin cứ sánh đôi,
| Nhảy xong một điệu là thôi, cùng về.
| Ai không có bạn đứng kề,
| Đếm riêng mấy đội bên lề là xong.
| Hỏi bao nhiêu khách trong phòng,
| Thì đừng hỏi điệu nhảy vòng vừa qua.
:::

Cô lau gương vớt ba đồng xu mới trong xô ra, đem mua sáu viên bi, mỗi đồng hai viên. Cô đặt bi lên khay, và chúng lăn lại gần nhau, rồi tản ra, rồi lại tụ vào. Alice và Oliver mỗi người đặt một luật cho những đống bi được phép có, và hai luật ấy chẳng có gì giống nhau. Vậy mà cả hai đếm ra cùng một số cách. Vì sao?

## Bí mật toán học

> **Phép đối hợp.** Một quy tắc $t$ trên một danh sách là **phép đối hợp** nếu $t(t(x))=x$ với mọi $x$ trong danh sách. Nếu $t(x)=x$ thì $x$ đứng một mình, và gọi là một **điểm bất động** của $t$.
>
> **Những cặp triệt tiêu.** Cho mỗi $x$ mang giá trị $+1$ hoặc $-1$. Nếu $t$ là phép đối hợp, và $x$ với $t(x)$ mang giá trị trái dấu mỗi khi $t(x)$ khác $x$, thì tổng tất cả các giá trị bằng tổng của riêng những phần tử đứng một mình.
>
> **Các đội.** Từ $n$ người, mỗi đội có nhiều nhất $m$ người, với $m\le n$:
> $$\binom n0-\binom n1+\cdots+(-1)^m\binom nm=(-1)^m\binom{n-1}m$$

Cách đọc các ký hiệu: $t(x)$ là bạn nhảy của $x$. Nếu một thẻ không tìm được bạn, ta coi nó là bạn của chính mình, nhờ thế quy tắc dùng được cho mọi thẻ trong danh sách. Số $\binom nk$ đếm các đội $k$ người lập từ $n$ người, còn $(-1)^m$ bằng $+1$ khi $m$ chẵn và bằng $-1$ khi $m$ lẻ. Vế phải là các đội $m$ người không có Alice, tức là chọn từ $n-1$ người. Khi $m=n$ thì không có đội nào như thế, và tổng bằng $0$. Trong truyện này $n=4$, $m=2$, và ta có $1-4+6=\binom32=3$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cách ghép không có lối về | Ba đội đứng trước thẻ của Alice | Kiểm tra mỗi cách ghép từ cả hai phía |
| Phép đối hợp | Bỏ Alice ra, thêm Alice vào | Có lối đi và lối về trong cùng một quy tắc |
| Trái dấu | Đồng xu trao tận tay | Làm cho mỗi cặp cho tổng bằng 0 |
| Còn thừa | Ba tấm thẻ bên lề sàn nhảy | Biết cả tổng chỉ nhờ vài phần tử |
| Không có dấu | 3 đồng xu nhưng 11 tấm thẻ | Biết điệu nhảy không nói lên điều gì |

## Thử nghĩ xem

1. Nếu các thẻ hỏi tên Oliver thay vì tên Alice thì ba thẻ nào phải nhảy một mình?
2. Có năm người đến, và mỗi đội có nhiều nhất ba người. Trong xô có thêm bao nhiêu xu so với lúc đầu, và dấu của kết quả nói lên điều gì?
3. Có người cho mỗi đội gặp đội gồm tất cả những người không ở trong đội ấy. Đội có bao nhiêu người cũng được. Cách này có dùng được với bốn người không? Với ba người thì sao?

::: {.answers}
**Lời giải.** 1. Các đội hai người không có Oliver: Alice và giáo sư, Alice và cô lau gương, giáo sư và cô lau gương. 2. Đứng một mình là các đội ba người lập từ bốn người không phải Alice, có 4 đội. Ba là số lẻ nên mỗi đội nhận một xu, và trong xô thiếu 4 đồng: $1-5+10-10=-4$. 3. Trong cả hai trường hợp, làm hai lượt là trở lại như cũ. Với bốn người, đội trống gặp đội bốn người, đội một người gặp đội ba người, đội hai người gặp đội hai người. Dấu không bao giờ đổi, nên không dùng được. Với ba người, đội chẵn luôn gặp đội lẻ, và tổng bằng 0.
:::

## Ghi chú lịch sử

**Pierre lật bài.** Trong cuốn sách của Pierre Rémond de Montmort về các trò chơi may rủi, in lần thứ hai năm 1713, có một người chia bài tên là Pierre. Ông lật từng lá bài và lần lượt đếm "một", "hai", "ba", cho đến "mười ba". Nếu không lần nào lá bài trùng với số ông đếm thì ông phải trả tiền. Chuyện ấy có hay xảy ra không? Hãy lấy chỉ bốn lá, đánh số từ 1 đến 4. Chúng có 24 thứ tự. Với mỗi lá, trừ đi 6 thứ tự mà lá ấy trùng. Với mỗi cặp lá, cộng lại 2 thứ tự mà cả hai cùng trùng, và cứ thế tiếp tục. Ta được $24-4\cdot6+6\cdot2-4\cdot1+1=9$ thứ tự không trùng lần nào. Dấu cộng và dấu trừ thay phiên nhau, với cùng lý do như chuyện mũ và khăn.

*Nguồn: "Montmort's Problême du Treize", MacTutor, Đại học St Andrews. Phép tính với bốn lá bài là của chúng tôi.*

**Một từ đã cũ.** Từ involution, tiếng Việt là phép đối hợp, xuất hiện từ rất lâu trước khi người ta dùng nó theo nghĩa này. Từ ấy có từ thời Gérard Desargues, người sống từ năm 1593 đến năm 1662.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (I)", MacTutor, Đại học St Andrews.*
