---
title: Đèn soi được bao xa?
form: 2
quote: "Tôi ngồi đúng ngay mép sáng. Nửa người bên trái đã đọc xong cả tờ báo rồi."
by: "Một vị khách của xưởng thừng, đang đòi lại nửa tiền vé"
---

Xưởng bện thừng cũ bên bờ sông vừa dài vừa tối, đến nỗi ai đánh rơi mũ ở đầu này thì đi tới đầu kia đã kịp mua cái khác. Bây giờ ở đó không ai bện thừng nữa. Giữa xưởng treo đúng một ngọn đèn, dưới đèn có bác giữ đèn sống với một xô sơn trắng.

Bác cần sơn để vẽ hai nét. Dọc sàn nhà có kẻ một đường thẳng chia vạch. Vạch $0$ nằm ngay dưới đèn, mỗi bước chân dài $0{,}1$, các vạch bên trái mang dấu trừ. Bên phải, chỗ ánh sáng dừng, bác muốn sơn một nét trắng, bên trái cũng một nét như thế. Nhưng ánh sáng của ngọn đèn này dừng ở đâu? Bên trái và bên phải có xa bằng nhau không?

## Ngọn đèn có vô số sợi bấc

Đèn này chẳng giống đèn thường. Có sợi bấc số $0$, sợi số $1$, sợi số $2$, và không có sợi cuối cùng. Đèn cũng không làm cho xưởng sáng lên. Ứng với mỗi vạch trên sàn, đèn chiếu một chấm sáng lên bức tường phía sau, và người đứng ở vạch ấy chỉ đọc được một điều: chấm sáng của mình cao bao nhiêu. Độ cao tính bằng gang tay.

Trên mỗi sợi bấc treo một cái nhãn ghi một số, $c_0,c_1,c_2,\ldots$, cho biết sợi ấy mạnh đến đâu. Tại vạch $x$, sợi bấc số $n$ lấy số trên nhãn rồi nhân với $x$, nhân đủ $n$ lần. Thế là sợi ấy dời chấm sáng đi $c_nx^n$ gang, dấu cộng thì lên, dấu trừ thì xuống. Ta gọi đó là *phần góp* của sợi bấc $n$. Tất cả các sợi hợp lại cho

$$c_0+c_1x+c_2x^2+c_3x^3+\cdots$$

Đó là một **chuỗi lũy thừa**, tức là một đa thức không có số hạng cuối. Chuỗi ấy chỉ cần cộng và nhân, vậy mà vẽ được những đường cong không đa thức nào vẽ nổi. (Ở đây $x^0$ là $1$, kể cả khi $x=0$: sợi số $0$ góp như nhau ở khắp nơi.)

Trên đèn của bác giữ đèn, nhãn nào cũng ghi $1$. Alice, cô bé có cuốn sổ tay luôn mang theo, ra đứng ở vạch $0{,}5$. Tại đó các phần góp là $1,\frac12,\frac14,\frac18,\ldots$, nên chấm sáng của cô nhích lên mỗi lần một ít hơn, rồi đứng yên ở $2$ gang.

![Hình 1. Bức tường sau lưng Alice, lúc cô đứng ở vạch 0,5. Mỗi sợi bấc nâng chấm sáng lên bằng nửa sợi trước, và chấm sáng đứng yên ở 2 gang.](figs/01-vi.svg)

Khi độ cao sau từng sợi bấc tiến về một số, ta nói rằng vạch ấy đọc được. Khi đó chuỗi hội tụ. Nếu các độ cao không tiến về số nào thì chẳng có gì để đọc, và bác giữ đèn bảo vạch ấy tối, kể cả khi chấm sáng vọt lên cao mãi.

## Oliver và cái trần nhà

Oliver cầm sổ thử lần lượt năm vạch. Bác giữ đèn thắp từng sợi bấc và hô to số sợi đang cháy.

| Số sợi đang cháy | Vạch 0,5 | Vạch 0,9 | Vạch 1 | Vạch 1,1 | Vạch −1 |
|---:|---:|---:|---:|---:|---:|
| 1 | 1,00 | 1,00 | 1 | 1,00 | 1 |
| 2 | 1,50 | 1,90 | 2 | 2,10 | 0 |
| 3 | 1,75 | 2,71 | 3 | 3,31 | 1 |
| 6 | 1,97 | 4,69 | 6 | 7,72 | 0 |
| 11 | 2,00 | 6,86 | 11 | 18,53 | 1 |
| 21 | 2,00 | 8,91 | 21 | 64,00 | 1 |

Ở vạch $0{,}9$ phải kiên nhẫn, nhưng rồi chấm sáng cũng đứng yên ở $10$ gang. Ở vạch $1$, mỗi sợi bấc nâng chấm sáng lên trọn một gang và không bao giờ có lúc nghỉ. Ở vạch $1{,}1$, sợi sau còn nâng mạnh hơn sợi trước. Trần xưởng cao $20$ gang, và sợi bấc thứ mười hai đã đưa chấm sáng vọt qua trần.

Ở vạch $-1$, các phần góp là $1,-1,1,-1,\ldots$. Chấm sáng nhảy qua nhảy lại giữa $1$ và $0$ mà không tiến về số nào. Như vậy với đèn này, mọi vạch nằm giữa $-1$ và $1$ đều đọc được, còn chính hai vạch $-1$ và $1$ thì không. Đây là chuỗi hình học, tổng của nó là $\frac1{1-x}$.

![Hình 2. Độ cao sau từng sợi bấc tại bốn vạch. Ở 0,5 và 0,9 độ cao tiến về một số. Ở 1,1 chấm sáng vọt qua trần, còn ở −1 thì nhảy qua nhảy lại.](figs/02-vi.svg)

::: {.verse}
**Ở vạch một phẩy một**

| Chấm vừa mới ở gang ba,
| Vừa quay lại đã vượt qua gang mười.
| Trần nhà hai chục gang thôi,
| Chấm xuyên thủng mái lên chơi với trời.
:::

## Gần hơn thì chắc hơn

Bác giữ đèn nhúng chổi vào sơn rồi dừng tay. "Làm sao bác biết được," bác nói, "là ở khoảng giữa không lẫn một vạch tối nào?"

Không thể có chuyện đó, và muốn thấy vì sao thì chẳng cần đọc nhãn. Giả sử với một ngọn đèn nào đó, ta chỉ biết một điều: vạch $2$ đọc được. Vậy tại đó các phần góp tiến về $0$, vì một tổng muốn đứng yên thì phải thôi nhúc nhích. Do đó trong các phần góp có một phần lớn nhất. Chẳng hạn tại vạch $2$ các phần góp là $6,-3,2,-\frac32,\frac65,\ldots$, không phần nào quá $6$ gang.

Bây giờ hãy bước về vạch $1$, gần đèn hơn một nửa. Sợi bấc số $n$ nhân với số của vạch $n$ lần, mà lần nào thừa số cũng chỉ còn một nửa. Vì thế phần góp của sợi ấy chỉ bằng $\frac1{2^n}$ phần góp ở vạch $2$, và nhiều nhất là

$$6,\quad\frac62,\quad\frac64,\quad\frac68,\quad\ldots,\quad\frac6{2^n},\quad\ldots$$

Các mức chặn này cộng lại được $12$. Bây giờ hãy dồn các phần mang dấu cộng vào một đống, các phần mang dấu trừ vào đống khác. Mỗi đống chỉ có cao thêm mà không đống nào vượt nổi $12$, nên cả hai đều phải đứng yên, và chấm sáng cũng đứng yên. Vậy vạch $1$ đọc được. Lý lẽ này đúng cho cả hai bên: ở vạch $-1$ các phần góp có độ lớn y như vậy. Ở vạch $1{,}8$ hay $-1{,}8$, mỗi thừa số còn $0{,}9$ so với trước, các mức chặn là $6\cdot0{,}9^n$, cộng lại được $60$.

![Hình 3. Các phần góp của cùng một ngọn đèn. Ở vạch 2 chúng nhỏ đi rất chậm. Ở vạch 1, không phần nào vượt mức chặn của mình: 6, 3, 3/2, 3/4 và tiếp tục như thế.](figs/03-vi.svg)

Tóm lại, một vạch đã đọc được thì mọi vạch gần đèn hơn cũng đọc được, cả bên phải lẫn bên trái. Còn nếu một vạch tối thì mọi vạch xa hơn cũng tối, vì nếu một vạch xa hơn mà đọc được, thì vạch tối kia, nằm gần đèn hơn, cũng phải đọc được. Riêng về vạch $-2$ thì ta không biết được gì, bởi vạch ấy không gần hơn vạch $2$. Trong ví dụ này vạch $-2$ tối: các phần góp ở đó là $6,3,2,\frac32,\ldots$, toàn dấu cộng. Đó là $6$ lần tổng $1+\frac12+\frac13+\frac14+\cdots$. Trong tổng này, $\frac13+\frac14$ đã hơn $\frac12$, bốn phần tiếp theo cộng lại cũng hơn $\frac12$, tám phần sau đó cũng vậy, nên số nào rồi tổng ấy cũng vượt qua.

Bây giờ cứ đi xa dần khỏi đèn. Đã gặp chỗ tối thì từ đó trở đi tối luôn, nên ánh sáng chỉ dừng một lần. Vì thế mỗi ngọn đèn có một khoảng cách $R$, bên trái và bên phải như nhau: gần hơn $R$ thì đọc được, xa hơn $R$ thì tối hết. Số ấy gọi là **bán kính hội tụ**. Bác giữ đèn gọi phần đọc được là vòng sáng. Trên đường thẳng của ta, vòng sáng là quãng từ $-R$ đến $R$, còn mép sáng chỉ là hai vạch ở hai đầu.

Cũng có thể treo đèn phía trên một vạch khác. Nếu đèn ở trên vạch $2$, các sợi bấc tính khoảng cách $x-2$ kể từ đó, và chuỗi là $c_0+c_1(x-2)+c_2(x-2)^2+\cdots$. Khi $R=3$, các vạch nằm giữa $-1$ và $5$ đọc được.

## So phần sau với phần trước

Làm sao tìm $R$ mà không phải đi dọc cả xưởng? Hãy so mỗi phần góp với phần ngay trước. Lấy các nhãn $\frac n{2^n}$. Từ sợi $n$ sang sợi $n+1$, phần góp được nhân với

$$\frac{n+1}{2^{n+1}}\cdot\frac{2^n}{n}\cdot|x|=\frac{n+1}{2n}\cdot|x|,$$

và khi $n$ lớn thì số này gần bằng $\frac{|x|}2$. Nếu $|x|$ nhỏ hơn $2$, về sau các phần góp cứ co lại theo một tỉ số nhỏ hơn $1$, và tổng hội tụ. Nếu $|x|$ lớn hơn $2$, các phần góp to dần lên. Vậy $R=2$. Đây chính là tiêu chuẩn tỉ số của các tổng. Trong bảng dưới, $n!$ là tích $1\cdot2\cdot3\cdots n$, chẳng hạn $4!=24$.

| Nhãn | Tỉ số giữa hai phần góp liền nhau, với các sợi về sau | R |
|---|---|---|
| $1,1,1,1,\ldots$ | $\lvert x\rvert$ | $1$ |
| $\frac n{2^n}$ | tiến về $\frac12\lvert x\rvert$ | $2$ |
| $\frac1{n!}$ | $\frac1{n+1}\lvert x\rvert$, tiến về $0$ | vô cực: vạch nào cũng đọc được |
| $n!$ | $(n+1)\lvert x\rvert$, lớn lên không giới hạn | $0$: chỉ đọc được ở vạch $0$ |
| $1,0,2,0,4,0,8,\ldots$ | $2x^2$, giữa hai sợi đang cháy liền nhau | $\frac1{\sqrt2}$, khoảng $0{,}707$ |

Ở ngọn đèn cuối bảng, cứ hai sợi thì một sợi tắt, mà ta không thể chia cho nhãn $0$. Khi ấy chỉ so những sợi đang cháy. Nếu các nhãn nhảy lung tung hơn nữa, tỉ số có thể không cho câu trả lời nào. Lúc đó ta lấy các căn $\sqrt[n]{|c_n|}$. Ở ngọn đèn cuối bảng, các căn lần lượt là $\sqrt2$ rồi $0$, rồi lại $\sqrt2$. Các số $0$ là của những sợi đã tắt. Còn căn $\sqrt2$ cho biết phần góp của một sợi đang cháy có độ lớn $(\sqrt2\,|x|)^n$, và số này chỉ tiến về $0$ khi $|x|$ nhỏ hơn $\frac1{\sqrt2}$. Vậy phải lấy căn lớn nhất, và $R$ là $1$ chia cho căn ấy. Công thức cho mọi ngọn đèn nằm ở phần Bí mật toán học.

## Hai nét sơn

Bác giữ đèn sơn hai nét ở $-1$ và $1$. "Thế chính hai nét sơn thì sao ạ?" Alice hỏi. "Có sáng không bác?" Điều này số $R$ không nói. Dưới đây là bốn ngọn đèn cùng có $R=1$, mà ở mép sáng thì không ngọn nào giống ngọn nào.

| Phần góp, kể từ sợi số 1 | Ở vạch −1 | Ở vạch 1 |
|---|---|---|
| $x^n$ | tối, nhảy qua nhảy lại | tối, lớn mãi |
| $\frac{x^n}n$ | đọc được | tối, lớn chậm |
| $\frac{(-1)^{n+1}x^n}n$ | tối | đọc được |
| $\frac{x^n}{n^2}$ | đọc được | đọc được |

Ta đã biết $1+\frac12+\frac13+\cdots$ vượt qua mọi số. Nếu các phần $\frac1n$ đổi dấu xen kẽ, chấm sáng lúc lên lúc xuống, lần sau nhúc nhích ít hơn lần trước, rồi đứng yên. Còn từ $n=2$ trở đi, $\frac1{n^2}$ nhỏ hơn $\frac1{n-1}-\frac1n$. Các hiệu này cộng lại được $1$, nên tổng các $\frac1{n^2}$ không vượt quá $2$. Đã đến mép thì phải xét chính cái tổng ở đó, mỗi nét sơn một lần.

![Hình 4. Bốn ngọn đèn. Chấm đặc là vạch đọc được, chấm rỗng là vạch tối.](figs/04-vi.svg)

Trong tủ còn một ngọn đèn làm bác giữ đèn mất ngủ. Các sợi bấc số lẻ đều tắt, các sợi còn lại lần lượt mang nhãn $1,-1,1,-1,\ldots$, nên đèn cho $1-x^2+x^4-x^6+\cdots$. Đây là chuỗi hình học, chỉ thay $x$ bằng $-x^2$, và tổng là $\frac1{1+x^2}$. Với ngọn đèn đầu tiên, ánh sáng dừng lại thì không có gì lạ: càng tới gần vạch $1$, đường cong $\frac1{1-x}$ càng vọt lên, trần nào cũng thủng. Còn đường cong $\frac1{1+x^2}$ là một ngọn đồi thoai thoải. Ở giữa đồi cao $1$ gang, hai bên thấp dần, chẳng có vạch nào hỏng cả.

![Hình 5. Bên trái, đường cong của ngọn đèn thứ nhất vọt lên ở vạch 1. Bên phải, đường cong của ngọn thứ hai là một ngọn đồi thoai thoải, thế mà đèn vẫn dừng ở −1 và 1. Các nét mảnh là độ cao sau 9 và 11 sợi bấc.](figs/05-vi.svg)

Vậy mà đèn vẫn dừng ở $1$. Các phần góp tại đó là $1,-1,1,-1$, ra xa hơn nữa thì chúng to dần. Cho nên đường cong hiền lành đến mấy cũng không bảo đảm đèn soi xa. Chỗ hỏng nấp ở đâu thì trên đường thẳng này không thấy được. Ở một tập sau, bên cạnh đường thẳng sẽ có thêm những số mới, và chỗ hỏng nằm trong số đó, cách đèn đúng một khoảng bằng $1$.

## Con đường đã đi

![Hình 6. Ở vạch x có đọc được đèn không? Hãy so khoảng cách với R.](figs/06-vi.svg)

::: {.verse}
**Hai bên một quãng**

| Vạch hai đọc được rõ ràng,
| Vào trong, đọc được cả hàng hai bên.
| Có chung một quãng quanh đèn,
| Bước qua quãng ấy, tối đen hai đầu.
| Đến ngay mép, chớ đoán mau,
| Thử từng bên một, trước sau cả hai.
:::

Sơn đã khô, bảy giờ tối xưởng mở cửa. Lúc ấy bác giữ đèn mới ngó vào can dầu. Bác không thể thắp vô số sợi bấc. Bác phải chọn một con số. Khách sẽ đứng khắp vòng sáng, người ở vạch $0{,}5$, người ở tận vạch $0{,}99$, và ai cũng đòi độ cao không lệch một sợi tóc. Phải thắp bao nhiêu sợi thì đủ cho tất cả mọi người cùng một lúc?

## Bí mật toán học

> Với mỗi chuỗi lũy thừa $\sum c_nx^n$ có một $R$ với $0\le R\le\infty$ sao cho:
>
> - nếu $|x|<R$ thì chuỗi hội tụ tuyệt đối,
> - nếu $|x|>R$ thì chuỗi phân kỳ.
>
> Tại $x=R$ và $x=-R$, cả hai khả năng đều có thể xảy ra. Nếu $\left|\dfrac{c_{n+1}}{c_n}\right|$ tiến về $L$ thì $R=\dfrac1L$.

Dấu $\sum$ là tổng theo mọi $n$ kể từ $0$. "Hội tụ tuyệt đối" nghĩa là khi lấy mọi phần góp với dấu cộng thì tổng vẫn hội tụ. Khi $R=0$, chỉ mỗi vạch ngay dưới đèn đọc được. Khi $R=\infty$, vạch nào cũng đọc được. Ở dòng cuối, $L=0$ cho $R=\infty$, $L=\infty$ cho $R=0$, và kể từ một $n$ nào đó không $c_n$ nào được bằng $0$. Công thức Cauchy và Hadamard là $R=1/\limsup\sqrt[n]{|c_n|}$, trong đó limsup (giới hạn trên) là số lớn nhất mà các căn cứ quay lại sát bên, hết lần này đến lần khác. Với đèn treo trên vạch $a$, hãy viết $x-a$ thay cho $x$. Khi đó vòng sáng đi từ $a-R$ đến $a+R$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chuỗi lũy thừa | Ngọn đèn có các sợi bấc 0, 1, 2, ..., mỗi sợi một nhãn | Làm việc với đa thức không dừng |
| Một mức chặn cho mọi phần góp | Gần hơn một nửa thì chúng nằm dưới $6,3,\frac32,\ldots$ | Thấy vì sao gần hơn thì chắc hơn |
| Bán kính hội tụ | Bên trái và bên phải cùng một số bước chân | Biết vạch nào đọc được |
| Hai vạch ở mép | Bốn ngọn đèn, bốn kết quả | Thử riêng từng đầu |
| Tỉ số và căn | So phần sau với phần trước | Tìm $R$ từ các nhãn |
| Ngọn đồi thoai thoải | Đồi còn kéo dài, ánh sáng thì không | Đừng xem đường cong mà đoán đèn |

## Thử nghĩ xem

1. Một ngọn đèn treo trên vạch $2$, sợi bấc số $n$ mang nhãn $\frac1{n2^n}$, kể từ sợi số $1$. Các vạch đọc được nằm giữa hai vạch nào? Ở hai đầu thì sao?
2. Oliver bảo cậu đã thấy một ngọn đèn treo trên vạch $0$ mà vạch $3$ đọc được, vạch $-2$ lại tối. Có thể như thế không?
3. Một ngọn đèn có các nhãn $1,1,3^2,1,3^4,1,3^6,\ldots$: sợi số $n$ mang nhãn $3^n$ nếu $n$ chẵn, và $1$ nếu $n$ lẻ. Các tỉ số ra sao, và $R$ bằng bao nhiêu?

::: {.answers}
**Lời giải.** 1. Tỉ số giữa hai phần góp liền nhau tiến về $\frac{|x-2|}2$, nên $R=2$ và vòng sáng đi từ $0$ đến $4$. Ở vạch $4$ các phần góp là $\frac1n$, vạch ấy tối. Ở vạch $0$ chúng là $\frac{(-1)^n}n$, chấm sáng lúc lên lúc xuống, mỗi lần một ít hơn, rồi đứng yên, nên đọc được. 2. Không. Vạch $-2$ gần đèn hơn vạch $3$, nên ở đó cũng phải đọc được. 3. Các tỉ số nhảy giữa những số rất lớn và rất nhỏ, không tiến về đâu cả. Các căn lần lượt là $3$ và $1$, vậy $R=\frac13$.
:::

## Ghi chú lịch sử

**Lấy số nhỏ hơn.** Ở Kerala, miền nam Ấn Độ, khoảng năm 1550 Jyesthadeva viết một cuốn sách bằng tiếng Malayalam. Trong đó ông tả lại một chuỗi của Madhava, người sống trước ông hơn một trăm năm. Chuỗi ấy tính một cung tròn từ sin và cosin của cung, và đó là một chuỗi lũy thừa. Jyesthadeva dặn thêm: giữa sin và cosin phải lấy số nhỏ hơn, nếu không thì các số hạng thu được "sẽ không nhỏ dần về không". Đó cũng là điều phải hỏi trước tiên ở mỗi vạch: các phần góp có tiến về $0$ không? Nếu không thì vạch ấy tối. Nếu có thì vẫn chưa kết luận được gì, như ngọn đèn có các phần góp $\frac{x^n}n$ ở vạch $1$ cho thấy.

*Nguồn: "Madhava of Sangamagrama", MacTutor, Đại học St Andrews.*

**Người thầy đòi hỏi quá nhiều.** Jacques Hadamard, người có tên trong công thức với các căn, từng dạy ở hai trường trung học tại Paris khi đang làm luận án. Bản luận án năm 1892 bàn về các hàm số xác định bởi chuỗi Taylor. Việc nghiên cứu của ông rất trôi chảy. Giờ dạy thì ít được khen hơn, có lẽ vì ông đòi hỏi ở học trò nhiều hơn sức của các em. Một trong những học trò ấy là Maurice Fréchet, sau này cũng thành nhà toán học, và hai người viết thư cho nhau suốt khoảng chín năm.

*Nguồn: "Jacques Salomon Hadamard", MacTutor, Đại học St Andrews.*
