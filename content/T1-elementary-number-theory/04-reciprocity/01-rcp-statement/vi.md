---
title: Câu trả lời từ phía bên kia
form: 2
quote: "Mười một năm nay tôi không thèm nói với ông ấy câu nào. Được cái ông ấy cũng chưa cãi lại lần nào."
by: "Bà Quennadom, nói với người đưa thư"
---

Có hai ngọn đồi nhìn nhau qua một thung lũng, và đã mười một năm nay không bên nào chào bên nào. Đồi phía đông trồng lê, người gác đồi là ông Pirrakarr, làm nghề bện dây thừng và chỉ tin những gì chính mắt mình thấy. Đồi phía tây trồng mộc qua, ở đó bà Quennadom giữ một quả chuông. Giữa hai đồi là sương mù, một thửa ruộng chung và một sự im lặng cũng là của chung.

Sau nhà mỗi người có một mặt đồng hồ bằng đá, tức là một con đường tròn có những vạch đánh số từ $0$. Mặt của ông Pirrakarr có bảy vạch, nên số của ông là $7$. Mặt của bà Quennadom có mười một vạch, nên số của bà là $11$. Muốn biết một số dừng ở vạch nào thì cứ đi vòng quanh đúng ngần ấy bước: trên mặt của ông, $11$ đi hết một vòng rồi dừng ở $4$. Một buổi sáng, bà Quennadom đi hết các bình phương trên mặt đồng hồ của mình xem có $7$ trong đó không, rồi gọi sang bên kia thung lũng: "Không!" Ông Pirrakarr tìm số $11$ trên mặt của mình rồi gọi lại: "Có!" Sương mù nuốt hết, chỉ để lọt chữ cuối cùng. Hai người ra sau nhà xem lại lần nữa. Bà vẫn thấy là không, ông vẫn thấy là có, thế là cả hai vào nhà đóng cửa.

"Có một người nói dối," mười một năm sau ông Pirrakarr bảo Alice và Oliver như thế, và cho mỗi bạn một quả lê. "Mùa xuân năm nào tôi cũng ra xem lại. Người ấy không phải tôi."

![Hình 1. Đồi của bà Quennadom ở phía tây, đồi của ông Pirrakarr ở phía đông. Chỉ có chữ cuối cùng lọt qua sương mù.](figs/01-vi.svg)

Vậy ai đã nói dối?

## Hai mặt đồng hồ, hai câu hỏi

Trên một mặt đồng hồ có $p$ vạch, ta gọi một số là **số chính phương** nếu có một tích $x\cdot x$ dừng ở cùng vạch với số ấy, riêng $0$ thì không tính. Cô bé Alice đi thử hết. Trên mặt bảy vạch, các số từ $1$ đến $6$ có bình phương là $1,4,2,2,4,1$. Vậy trên mặt này $1$, $2$ và $4$ là số chính phương, và số $11$ dừng ở $4$ nên cũng được tính. Trên mặt mười một vạch, các số chính phương là $1$, $3$, $4$, $5$ và $9$. Không có $7$.

![Hình 2. Hai mặt đồng hồ. Vạch xanh là số chính phương. Bên trái, 11 đi hết một vòng rồi dừng ở vạch 4 màu xanh. Bên phải, 7 dừng ở một vạch trống.](figs/02-vi.svg)

Vậy là chẳng ai nói dối. Ông trả lời câu "$11$ có là số chính phương trên mặt $7$ vạch không", còn bà trả lời câu "$7$ có là số chính phương trên mặt $11$ vạch không". Suốt mười một năm, người nào cũng đi kiểm tra nhầm câu.

Loại câu hỏi này có một dấu viết tắt, gọi là ký hiệu Legendre. Với một số nguyên tố lẻ $p$,

$$\left(\frac ap\right)=\begin{cases}1&\text{nếu }a\text{ là số chính phương trên mặt }p\text{ vạch},\\-1&\text{nếu không phải},\\0&\text{nếu }a\text{ dừng ở }0.\end{cases}$$

Trông giống phân số mà không phải phân số. Ở đây không có phép chia nào, số viết bên dưới là mặt đồng hồ. Buổi sáng năm ấy, câu trả lời của ông Pirrakarr là $\left(\frac{11}7\right)=1$, của bà Quennadom là $\left(\frac7{11}\right)=-1$.

::: {.verse}
**Mười một năm**

| Bà rung chuông, hét: "Không đâu!"
| Bên kia ông ngó hồi lâu, gọi sang:
| "Có mà, tôi thấy rõ ràng!"
| Bà ra xem lại, nhẹ nhàng: vẫn không.
| Thế là chung một cánh đồng
| Mà mười một Tết trong lòng giận nhau.
| Nào hay đúng cả từ đầu:
| Hai câu hỏi khác, có đâu ai lầm.
:::

## Một cái bảng tự soi gương

Oliver rút ra một kết luận nghe có lý. Mặt đồng hồ bảy vạch chưa từng nghe nói đến số mười một, mặt mười một vạch cũng chưa từng nghe nói đến số bảy. Vậy hai câu trả lời chẳng liên quan gì đến nhau, tung đồng xu cho từng câu cũng được.

Điều ấy có thể đem ra thử. Hai bạn lấy mười bốn số nguyên tố lẻ từ $3$ đến $47$ và hỏi từng số về từng số còn lại. Câu "$p$ có là số chính phương trên mặt $q$ vạch không" được ghi vào hàng $p$, cột $q$: có thì tô xanh, không thì tô màu cát. Nếu Oliver đúng, các màu phải nằm lung tung, chẳng theo lối nào.

![Hình 3. Hàng p, cột q: màu xanh nghĩa là p là số chính phương trên mặt q vạch. Vòng tròn đánh dấu những ô mà ô đối diện qua đường chéo có màu khác.](figs/03-vi.svg)

Nhưng không phải thế. Câu hỏi về $p$ và $q$ nằm đối diện với câu hỏi về $q$ và $p$ qua đường chéo, như người đứng trước gương. Và phần lớn các ô trong gương có cùng màu với ô thật. Bảng có $91$ cặp số nguyên tố thì ở $63$ cặp, hai câu trả lời giống nhau. Nếu tung đồng xu thì chỉ được chừng $45$ cặp.

Ở $28$ cặp còn lại, hai câu trả lời trái ngược, mà những cặp này cũng không nằm lung tung. Các hàng $5$, $13$, $17$, $29$, $37$ và $41$ không có vòng tròn nào. Tám hàng kia thì có vòng tròn ở đúng những chỗ mà hai trong tám số ấy gặp nhau. Các số $5,13,17,29,37,41$ có gì chung? Đem chia cho $4$ thì số nào cũng dư $1$. Còn tám số kia, $3,7,11,19,23,31,43,47$, đều dư $3$.

| $p$ chia 4 dư | $q$ chia 4 dư | Hai câu trả lời |
|:---:|:---:|:---|
| 1 | 1 | giống nhau |
| 1 | 3 | giống nhau |
| 3 | 1 | giống nhau |
| 3 | 3 | trái ngược |

Số bảy chia cho $4$ dư $3$, số mười một cũng dư $3$. Hai người gác đồi đã giận nhau vì đúng một trong $28$ cặp mà bên nào cũng nói thật, vậy mà hai lời vẫn trái nhau.

Đến lúc này giáo sư Abel mới cho biết tên. Với hai số nguyên tố lẻ khác nhau $p$ và $q$, hai câu trả lời giống nhau, trừ khi cả hai số chia cho $4$ đều dư $3$, lúc ấy chúng trái ngược. Đó là **luật tương hỗ bậc hai**: "bậc hai" vì nói về bình phương, "tương hỗ" vì bên này hỏi bên kia và bên kia hỏi lại. Viết gọn trong một dòng:

$$\left(\frac pq\right)\left(\frac qp\right)=(-1)^{\frac{p-1}2\cdot\frac{q-1}2}.$$

Vế trái bằng $1$ khi hai câu trả lời giống nhau và bằng $-1$ khi chúng khác nhau. Vế phải chỉ cần biết số mũ chẵn hay lẻ. Bỏ vạch $0$ đi thì $\frac{p-1}2$ là một nửa số vạch còn lại. Khi $p$ chia cho $4$ dư $1$, số vạch còn lại chia hết cho bốn nên một nửa của nó là số chẵn: với $13$ là $6$. Khi $p$ chia cho $4$ dư $3$ thì một nửa ấy là số lẻ: với $11$ là $5$. Mà một tích chỉ lẻ khi cả hai thừa số đều lẻ. Với $7$ và $11$ thì tích là $3\cdot5=15$, và $(-1)^{15}=-1$. Với $5$ và $11$ thì tích là $2\cdot5=10$, và $(-1)^{10}=1$.

Oliver đã sẵn sàng tin luật này suốt đời. Giáo sư hỏi cậu còn bỏ sót bao nhiêu số nguyên tố. Oliver đành nhận là gần như tất cả. Truyện sau sẽ bắt đầu đi tìm một lý do đúng cho cả những số ấy. Còn bây giờ, ta hãy xem luật ấy làm được gì đã.

## Đi xuống cầu thang

Số $5$ có là số chính phương trên mặt $41$ vạch không? Có thể đi thử hai mươi bình phương. Cũng có thể lật ngược câu hỏi: $41$ có là số chính phương trên mặt $5$ vạch không? Số $5$ chia cho $4$ dư $1$ nên hai câu trả lời giống nhau. Trên mặt nhỏ, $41$ dừng ở $1$, tức là $1\cdot1$. Câu trả lời là có, trên cả hai mặt. Quả thật $13\cdot13=169=5+4\cdot41$.

Bây giờ hãy hỏi một câu mà đi bộ thì chẳng ai buồn trả lời: $219$ có là số chính phương trên mặt $383$ vạch không?

Số $219=3\cdot73$ không phải số nguyên tố, mà luật chỉ nói về số nguyên tố. Vậy ta hỏi về $3$, hỏi về $73$, rồi nhân hai dấu với nhau. Việc này được phép, như ta đã biết từ Hang Tiếng Vọng ở chương trước, nhưng có một điều lạ: không nhân với không lại là có. Trên mặt bảy vạch, cả $3$ lẫn $5$ đều không phải số chính phương. Tích của chúng là $15$ dừng ở $1$, và $1$ thì phải.

- Với $3$: cả $3$ và $383$ chia cho $4$ đều dư $3$, nên câu trả lời đổi ngược. Trên mặt ba vạch, $383$ dừng ở $2$, trên mặt này đó không phải số chính phương. Ngược với không là có.
- Với $73$: số này chia cho $4$ dư $1$, nên câu trả lời giữ nguyên. Trên mặt $73$ vạch, $383$ dừng ở $18=2\cdot3\cdot3$. Thừa số $3\cdot3$ là số chính phương trên mọi mặt như thế, nên cho câu trả lời có. Vậy chỉ còn câu hỏi về số $2$.

![Hình 4. Từ 383 đi xuống đến hai câu hỏi nhỏ. Mũi tên có dấu chéo thì đổi ngược câu trả lời.](figs/04-vi.svg)

Câu hỏi cuối thì luật không trả lời được, vì $2$ không phải số lẻ. Số $2$ có quy tắc riêng, và $-1$, vạch đứng ngay trước $0$, cũng vậy. Ta đã gặp cả hai ở chương trước:

| Trên mặt $p$ vạch | 3 | 5 | 7 | 11 | 13 | 17 | Quy tắc |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---|
| $2$ là số chính phương? | không | không | có | không | không | có | có, nếu $p$ chia 8 dư 1 hoặc 7 |
| $-1$ là số chính phương? | không | có | không | không | có | có | có, nếu $p$ chia 4 dư 1 |

Mà $73=9\cdot8+1$, nên trên mặt ấy $2$ là số chính phương. Có nhân với có vẫn là có: $219$ là số chính phương trên mặt $383$ vạch. Đó là bình phương của số nào thì luật không nói. Oliver đi tìm đến tận tối: $169\cdot169=219+74\cdot383$.

## Một số và mọi mặt đồng hồ

Cũng có thể giữ nguyên con số và cho mặt đồng hồ thay đổi. Số vạch $p$ là số nguyên tố nào thì $3$ là số chính phương trên mặt $p$ vạch?

Ta lại lật ngược và hỏi về $p$ trên mặt ba vạch. Chia $p$ cho ba: dư $1$ thì câu trả lời ở đó là có, dư $2$ thì là không. Rồi chia $p$ cho bốn: nếu dư $3$ thì lật ngược làm câu trả lời đổi theo. Biết $p$ chia mười hai dư bao nhiêu là biết cả hai số dư ấy. Thế là có thể xếp các số nguyên tố lên một chiếc đồng hồ mười hai giờ. Số nguyên tố lớn hơn $3$ chỉ đứng được ở $1$, $5$, $7$ hoặc $11$ giờ, vì ở các giờ khác, số nào cũng chia hết cho $2$ hoặc cho $3$.

![Hình 5. Các số nguyên tố từ 5 đến 97 trên chiếc đồng hồ mười hai giờ. Ở một giờ và mười một giờ thì 3 là số chính phương, ở năm giờ và bảy giờ thì không.](figs/05-vi.svg)

| Giờ của $p$ | Trên mặt 3 vạch, $p$ là số chính phương? | Lật ngược có đổi không? | Trên mặt $p$ vạch, $3$ là số chính phương? |
|:---:|:---:|:---:|:---:|
| 1 | có | không | có |
| 5 | không | không | không |
| 7 | có | có | không |
| 11 | không | có | có |

Số $97$ đứng ở một giờ, vậy $3$ là số chính phương trên mặt $97$ vạch, và quả thật $10\cdot10=3+97$. Số $101$ đứng ở năm giờ nên trên mặt $101$ vạch thì không. Nếu luật này đúng thì bốn giờ ấy trả lời thay cho mọi số nguyên tố lớn hơn $3$.

## Con đường đã đi

![Hình 6. Con đường đã đi.](figs/06-vi.svg)

::: {.verse}
**Hai số nguyên tố hỏi nhau**

| Cứ chia cho $4$ mà xem:
| có một bên dư một
| thì hai lời giống nhau,
| hỏi bên nào cũng tốt.
|
| Cả hai cùng dư ba,
| là hai lời trái ngược.
| Ông bảo có, bà không,
| vẫn uống trà chung được!
:::

Alice đề nghị cử một người sang báo cho bà Quennadom biết là xưa nay bà vẫn đúng. Như thế, ông Pirrakarr nói, cũng có nghĩa là xưa nay ông vẫn đúng, mà đã đúng thì việc gì phải lội qua sương mù.

Nhưng còn một điều làm hai bạn không yên. Làm sao mặt đồng hồ bảy vạch lại biết chuyện trên mặt mười một vạch? Muốn hiểu thì phải xem câu trả lời "có" hay "không" từ đâu mà ra. Vì thế câu hỏi cho ngày mai là: trên mặt đồng hồ có thứ gì đếm được, mà đếm xong là biết có hay không, chẳng cần tìm một số chính phương nào?

## Bí mật toán học

> **Số chính phương trên mặt đồng hồ:** cho $p$ là số nguyên tố lẻ. Số $a$ không chia hết cho $p$ gọi là **thặng dư bậc hai** modulo $p$ nếu có $x$ để $a\equiv x^2\pmod p$. Nếu không có $x$ như thế thì $a$ là phi thặng dư bậc hai. **Ký hiệu Legendre** $\left(\frac ap\right)$ bằng $1$ với thặng dư bậc hai, bằng $-1$ với phi thặng dư bậc hai, và bằng $0$ nếu $p$ là ước của $a$.
>
> **Luật tương hỗ bậc hai:** với hai số nguyên tố lẻ khác nhau $p$ và $q$,
> $$\left(\frac pq\right)\left(\frac qp\right)=(-1)^{\frac{p-1}2\cdot\frac{q-1}2}.$$
> Vậy hai ký hiệu bằng nhau, trừ khi $p\equiv q\equiv3\pmod 4$, lúc ấy chúng trái dấu.
>
> **Hai quy tắc bổ sung:** $\left(\frac{-1}p\right)=1$ khi và chỉ khi $p\equiv1\pmod4$, còn $\left(\frac2p\right)=1$ khi và chỉ khi $p\equiv1$ hoặc $7\pmod8$.
>
> **Ví dụ với một số ở trên:** với số nguyên tố $p>3$, $\left(\frac3p\right)=1$ khi và chỉ khi $p\equiv1$ hoặc $11\pmod{12}$.

Dấu $a\equiv b\pmod p$, đọc là "$a$ đồng dư với $b$ modulo $p$", nghĩa là $a$ và $b$ dừng ở cùng một vạch trên mặt $p$ vạch. Ở đây luật mới chỉ được phát biểu, chưa được chứng minh.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\left(\frac ap\right)$ | Một chữ "có" hoặc "không", bên dưới là mặt đồng hồ | Hỏi "có là số chính phương không" bằng một dấu, không phải phân số |
| Hai câu hỏi | Hai ngọn đồi gọi nhau | Hiểu vì sao cả hai người đều đúng |
| Luật của hai ngọn đồi | Cái bảng tự soi gương | Đổi câu hỏi này thành câu hỏi kia |
| Cả hai chia cho $4$ đều dư 3 | Những vòng tròn trong bảng | Trường hợp duy nhất hai câu trả lời trái nhau |
| Tách, lật, đi vòng | Cầu thang từ 383 đi xuống | Trả lời mà không cần tìm số nào |
| Giữ con số, đổi mặt đồng hồ | Chiếc đồng hồ mười hai giờ | Một quy tắc cho mọi số nguyên tố |

## Thử nghĩ xem

1. Số $29$ có là số chính phương trên mặt $43$ vạch không? Ở mỗi bước, hãy nói vì sao câu trả lời giữ nguyên hay đổi ngược.
2. Vì sao hai câu hỏi về $23$ và $47$ phải có hai câu trả lời khác nhau? Câu nào nhìn ra ngay được?
3. Với những số nguyên tố $p$ nào thì $5$ là số chính phương trên mặt $p$ vạch? Vì sao ở đây chỉ cần đồng hồ năm giờ, còn với $3$ phải cần mười hai giờ?

::: {.answers}
**Lời giải.** 1. Không. Số $29$ chia cho $4$ dư $1$, nên lật ngược mà câu trả lời giữ nguyên, và ta hỏi về $43$ trên mặt $29$ vạch. Số này dừng ở $14=2\cdot7$. Ở đó $2$ không phải số chính phương vì $29$ chia cho $8$ dư $5$, còn $7$ thì phải, vì $6\cdot6=7+29$. Không nhân với có là không. 2. Cả hai số chia cho $4$ đều dư $3$. Trên mặt $23$ vạch, số $47$ dừng ở $1$, và đó là số chính phương. Vậy $23$ không phải số chính phương trên mặt $47$ vạch. 3. Với $p=5$ thì không, vì $5$ dừng ở $0$. Với các số khác: có, nếu $p$ chia cho $5$ dư $1$ hoặc $4$. Số $5$ chia cho $4$ dư $1$, nên lật ngược lúc nào câu trả lời cũng giữ nguyên, và $p$ chia cho $4$ dư bao nhiêu không còn quan trọng nữa.
:::

## Ghi chú lịch sử

**Một năm bị giày vò.** Tháng 3 năm 1795, Carl Friedrich Gauss tìm ra luật này nhờ thử với các con số, giống như Alice và Oliver. Có bảng số rồi, ông vẫn chưa yên. Về sau ông viết: "Suốt một năm trời, định lý này giày vò tôi và ngốn hết sức lực của tôi." Ngày 8 tháng 4 năm 1796 ông có được chứng minh, khi mới mười tám tuổi. Ông gọi luật này là định lý vàng, cả đời quay lại với nó, và công bố sáu chứng minh. Những người khác tiếp tục, và một danh sách trên mạng đã đếm được $266$.

*Nguồn: bài điểm sách bản tiếng Anh của "Disquisitiones Arithmeticae", Canadian Mathematical Bulletin; Warnock, "Investigating Proofs of the Quadratic Reciprocity Law", Georgia College; S. Wright, "Quadratic Residues and Non-Residues: Selected Topics", arXiv 1408.0235.*

**Người để lại ký hiệu.** Euler đã gặp luật này từ trước, và năm 1785 Adrien-Marie Legendre phát biểu nó theo dạng ta dùng ngày nay. Ông cũng nghĩ ra ký hiệu để nói luật ấy cho thật gọn. Nhưng chứng minh của ông có một lỗ hổng: ở một chỗ ông cần đến những số nguyên tố thuộc một loại nhất định, không chỉ ra được là có những số như thế, và chính ông cũng thừa nhận điều ấy. Vậy nên ký hiệu mang tên ông, còn chứng minh đầy đủ đầu tiên thuộc về một chàng trai mười tám tuổi.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Adrien-Marie Legendre", MacTutor; S. Wright, sách đã dẫn.*
