---
title: Câu trả lời từ phía bên kia
form: 2
quote: "Mười một năm nay tôi không thèm nói với ông ấy câu nào. Được cái ông ấy cũng chưa cãi lại lần nào."
by: "Bà Quennadom, nói với người đưa thư"
---

Có hai ngọn đồi nhìn nhau qua một thung lũng, và đã mười một năm nay không bên nào chào bên nào. Đồi phía đông trồng lê, chủ đồi là ông Pirrakarr, làm nghề bện dây thừng và chỉ tin những gì chính mắt mình thấy. Đồi phía tây trồng mộc qua, ở đó bà Quennadom giữ một quả chuông. Giữa hai đồi là sương mù, một thửa ruộng chung và một sự im lặng cũng là của chung.

Chuyện bắt đầu từ một câu hỏi. Sau nhà mỗi người có một mặt đồng hồ bằng đá, tức là một con đường tròn có những vạch đánh số từ $0$. Của ông có bảy vạch, của bà có mười một. Muốn biết một số nằm ở đâu thì cứ đi vòng quanh đúng ngần ấy bước, dừng ở vạch nào thì nó ở vạch ấy: trên mặt bảy vạch, $11$ đi hết một vòng rồi dừng ở $4$. Một buổi sáng, bà Quennadom đi hết các bình phương trên mặt đồng hồ của mình để tìm số của ông, rồi gọi sang bên kia thung lũng: "Không!" Ông Pirrakarr cũng làm như vậy với số của bà rồi gọi lại: "Có!" Sương mù nuốt hết, chỉ để lọt chữ cuối cùng. Hai người ra sau nhà xem lại mặt đồng hồ của mình, thấy ngược hẳn với lời vừa nghe, bèn vào nhà đóng cửa.

"Có một người nói dối," mười một năm sau ông Pirrakarr bảo Alice và Oliver như thế, và cho mỗi bạn một quả lê. "Mùa xuân năm nào tôi cũng ra xem lại. Người ấy không phải tôi."

![Hình 1. Đồi của bà Quennadom ở phía tây, đồi của ông Pirrakarr ở phía đông. Chỉ có chữ cuối cùng lọt qua sương mù.](figs/01-vi.svg)

Vậy ai đã nói dối?

## Hai mặt đồng hồ, hai câu hỏi

Trên một mặt đồng hồ có $p$ vạch, ta gọi một số là **số chính phương** nếu nó dừng đúng chỗ một tích $x\cdot x$ nào đó dừng lại, riêng $0$ thì không tính. Cô bé Alice đi thử hết. Trên mặt bảy vạch, các số từ $1$ đến $6$ có bình phương là $1,4,2,2,4,1$. Vậy ở đó $1$, $2$ và $4$ là số chính phương, và số $11$ dừng ở $4$ nên cũng được tính. Trên mặt mười một vạch, các số chính phương là $1$, $3$, $4$, $5$ và $9$. Không có $7$.

![Hình 2. Hai mặt đồng hồ. Vạch xanh là số chính phương. Bên trái, 11 đi hết một vòng rồi dừng ở vạch 4 màu xanh. Bên phải, 7 dừng ở một vạch trống.](figs/02-vi.svg)

Vậy là chẳng ai nói dối. Ông trả lời câu "$11$ có là số chính phương trên mặt $7$ vạch không", còn bà trả lời câu "$7$ có là số chính phương trên mặt $11$ vạch không". Hai câu nghe na ná như "anh ấy có quen chị ấy không" và "chị ấy có quen anh ấy không", nhưng là hai câu khác nhau. Suốt mười một năm, người nào cũng đi kiểm tra nhầm câu.

Để khỏi nhầm như thế, hai bạn dùng một dấu ngắn gọn dành riêng cho loại câu hỏi này, gọi là ký hiệu Legendre. Với một số nguyên tố lẻ $p$,

$$\left(\frac ap\right)=\begin{cases}1&\text{nếu }a\text{ là số chính phương trên mặt }p\text{ vạch},\\-1&\text{nếu không phải},\\0&\text{nếu }a\text{ dừng ở }0.\end{cases}$$

Trông giống phân số mà không phải phân số. Ở đây không có phép chia nào, số viết bên dưới là mặt đồng hồ. Buổi sáng năm ấy, câu trả lời của ông Pirrakarr là $\left(\frac{11}7\right)=1$, của bà Quennadom là $\left(\frac7{11}\right)=-1$.

::: {.verse}
**Mười một năm**

| Bà rung chuông, hét: "Không đâu!"
| Bên kia ông ngắm hồi lâu: rõ ràng!
| Ông hô: "Có chứ!" oang oang,
| Bên này bà thử, lại càng thấy không.
| Thế là chung một cánh đồng
| Mà mười một Tết vắng không một lời.
| Hỏi ra đúng cả hai nơi,
| Hai câu hỏi khác, ai người nghĩ ra?
:::

## Một cái bảng tự soi gương

Oliver rút ra một kết luận nghe rất có lý. Mặt đồng hồ bảy vạch chưa từng nghe nói đến số mười một, mặt mười một vạch cũng chưa từng nghe nói đến số bảy. Vậy hai câu trả lời chẳng liên quan gì đến nhau, tung đồng xu cho từng câu cũng được.

Điều ấy có thể đem ra thử. Hai bạn lấy mười bốn số nguyên tố lẻ từ $3$ đến $47$ và hỏi từng số về từng số còn lại. Câu "$p$ có là số chính phương trên mặt $q$ vạch không" được ghi vào hàng $p$, cột $q$: có thì tô xanh, không thì tô màu cát. Nếu Oliver đúng, cái bảng phải trông như một nền nhà bị ai đánh đổ cả chồng gạch.

![Hình 3. Hàng p, cột q: màu xanh nghĩa là p là số chính phương trên mặt q vạch. Vòng tròn đánh dấu những ô mà ô đối diện qua đường chéo có màu khác.](figs/03-vi.svg)

Nhưng không phải thế. Câu hỏi về $p$ và $q$ nằm đối diện với câu hỏi về $q$ và $p$ qua đường chéo, như người đứng trước gương. Và phần lớn các ô trong gương có cùng màu với ô thật. Bảng có $91$ cặp số nguyên tố thì ở $63$ cặp, hai câu trả lời giống nhau. Đồng xu không làm được như vậy.

Ở $28$ cặp còn lại, hai câu trả lời trái ngược, mà những cặp này cũng không nằm lung tung. Các hàng $5$, $13$, $17$, $29$, $37$ và $41$ không có vòng tròn nào. Tám hàng kia thì có vòng tròn ở đúng những chỗ mà hai trong tám số ấy gặp nhau. Các số $5,13,17,29,37,41$ có gì chung? Đem chia cho bốn thì số nào cũng dư $1$. Còn tám số kia, $3,7,11,19,23,31,43,47$, đều dư $3$.

| $p$ chia 4 dư | $q$ chia 4 dư | Hai câu trả lời |
|:---:|:---:|:---|
| 1 | 1 | giống nhau |
| 1 | 3 | giống nhau |
| 3 | 1 | giống nhau |
| 3 | 3 | trái ngược |

Số bảy chia bốn dư $3$, số mười một cũng dư $3$. Hai người giữ đồi đã giận nhau vì đúng một trong những cặp số mà ai cũng nói thật, vậy mà lời vẫn trái nhau.

Đến lúc này giáo sư Abel mới cho biết tên. Với hai số nguyên tố lẻ khác nhau $p$ và $q$, hai câu trả lời giống nhau, trừ khi cả hai số chia bốn đều dư $3$, lúc ấy chúng trái ngược. Đó là **luật tương hỗ bậc hai**: "bậc hai" vì nói về bình phương, "tương hỗ" vì bên này hỏi bên kia và bên kia hỏi lại. Các nhà toán học viết gọn trong một dòng:

$$\left(\frac pq\right)\left(\frac qp\right)=(-1)^{\frac{p-1}2\cdot\frac{q-1}2}.$$

Vế trái bằng $1$ khi hai câu trả lời giống nhau và bằng $-1$ khi chúng khác nhau. Vế phải chỉ cần biết số mũ chẵn hay lẻ. Số $\frac{p-1}2$ là một nửa số vạch, không kể vạch $0$. Nó chẵn nếu $p$ chia bốn dư $1$, lẻ nếu dư $3$. Mà một tích chỉ lẻ khi cả hai thừa số đều lẻ. Với $7$ và $11$, hai nửa ấy là $3$ và $5$, tích là $15$, và $(-1)^{15}=-1$. Với $5$ và $11$ thì là $2$ và $5$, và $(-1)^{10}=1$.

Oliver đã sẵn sàng tin luật này suốt đời. Giáo sư hỏi cậu còn bỏ sót bao nhiêu số nguyên tố. Câu trả lời là: gần như tất cả. Một cái bảng có mười bốn số nguyên tố đủ để giục ta đi tìm lý do, chứ chưa phải là lý do. Câu chuyện sau sẽ bắt đầu đi tìm. Còn trong chuyện này, ta hãy xem luật ấy làm được gì đã.

## Đi xuống cầu thang

Số $5$ có là số chính phương trên mặt $41$ vạch không? Có thể đi thử hai mươi bình phương. Cũng có thể lật ngược câu hỏi. Số $5$ chia bốn dư $1$ nên hai câu trả lời giống nhau, mà trên mặt năm vạch thì $41$ dừng ở $1$, tức là $1\cdot1$. Câu trả lời là có, cho cả hai phía. Quả thật $13\cdot13=169=5+4\cdot41$.

Mặt đồng hồ lớn đã biến mất. Luật đưa số lớn lên trên, ở đó nó đi vòng quanh mặt nhỏ, và cái còn lại nhỏ hơn cả hai số ban đầu. Vậy hãy hỏi một câu mà chẳng ai muốn đi bộ để trả lời: $219$ có là số chính phương trên mặt $383$ vạch không?

Số $219=3\cdot73$ không phải số nguyên tố. Luật chỉ nói về số nguyên tố, nên phải tách số ở trên ra. Việc này được phép, vì dấu của một tích bằng tích của các dấu, như ta đã biết từ Hang Tiếng Vọng ở chương trước.

- Với $3$: cả $3$ và $383$ chia bốn đều dư $3$, nên câu trả lời đổi ngược. Trên mặt ba vạch, $383$ dừng ở $2$, chỗ ấy không phải số chính phương. Ngược với không là có.
- Với $73$: số này chia bốn dư $1$, nên câu trả lời giữ nguyên. Trên mặt $73$ vạch, $383$ dừng ở $18=2\cdot3\cdot3$. Bình phương $3\cdot3$ không làm thay đổi gì, vậy chỉ còn câu hỏi về số $2$.

![Hình 4. Từ 383 đi xuống đến hai câu hỏi nhỏ. Mũi tên có dấu chéo thì đổi ngược câu trả lời.](figs/04-vi.svg)

Câu hỏi cuối thì luật không trả lời được, vì $2$ không phải số lẻ. Số $2$ có quy tắc riêng, và $-1$, vạch đứng ngay trước $0$, cũng vậy. Ta đã gặp cả hai ở chương trước:

| Trên mặt $p$ vạch | 3 | 5 | 7 | 11 | 13 | 17 | Quy tắc |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---|
| $2$ là số chính phương? | không | không | có | không | không | có | có, nếu $p$ chia 8 dư 1 hoặc 7 |
| $-1$ là số chính phương? | không | có | không | không | có | có | có, nếu $p$ chia 4 dư 1 |

Mà $73$ chia tám dư $1$, nên ở đó $2$ là số chính phương. Có nhân với có vẫn là có: $219$ là số chính phương trên mặt $383$ vạch. Oliver muốn nhìn tận mắt, và đến tối cậu tìm ra: $169\cdot169=219+74\cdot383$. Luật cho biết có một số như thế. Còn đó là số nào thì luật không nói.

## Một số và mọi mặt đồng hồ

Từ nãy đến giờ, mỗi mặt đồng hồ là một câu hỏi mới. Nhưng cũng có thể giữ nguyên số ở trên và cho mặt đồng hồ thay đổi, và ở đây luật làm được điều mà có đi bộ bao lâu cũng không làm nổi. Với những số nguyên tố $p$ nào thì $3$ là số chính phương?

Ta lật ngược câu hỏi. Trên mặt ba vạch, câu trả lời tùy vào số dư khi chia $p$ cho ba: $1$ là số chính phương, $2$ thì không. Còn lật ngược có làm đổi câu trả lời hay không là tùy vào số dư khi chia $p$ cho bốn. Biết $p$ chia mười hai dư bao nhiêu là biết cả hai điều ấy. Thế là có thể xếp các số nguyên tố lên một chiếc đồng hồ mười hai giờ. Số nguyên tố lớn hơn $3$ chỉ đứng được ở $1$, $5$, $7$ hoặc $11$ giờ, vì ở các giờ khác, số nào cũng chia hết cho $2$ hoặc cho $3$.

![Hình 5. Các số nguyên tố từ 5 đến 97 trên chiếc đồng hồ mười hai giờ. Ở một giờ và mười một giờ thì 3 là số chính phương, ở năm giờ và bảy giờ thì không.](figs/05-vi.svg)

Ở một giờ, $p$ chia ba dư $1$ và chia bốn dư $1$: có, và vẫn là có. Ở năm giờ, hai số dư là $2$ và $1$: không, và vẫn là không. Ở bảy giờ là $1$ và $3$: có, đổi thành không. Ở mười một giờ là $2$ và $3$: không, đổi thành có. Vậy $3$ là số chính phương trên mặt $97$ vạch, và quả thật $10\cdot10=3+97$. Số $101$ đứng ở năm giờ nên trên mặt của nó thì không, và chẳng ai phải đi hết năm mươi bình phương mới biết. Nếu luật này đúng thì bốn giờ trên mặt đồng hồ trả lời thay cho tất cả các số nguyên tố trên đời.

## Con đường đã đi

![Hình 6. Con đường đã đi.](figs/06-vi.svg)

::: {.verse}
**Hai số nguyên tố hỏi nhau**

| Cứ chia bốn mà xem:
| có một bên dư một
| thì hai lời giống nhau,
| hỏi bên nào cũng tốt.
|
| Cả hai cùng dư ba,
| là hai lời trái ngược.
| Ông bảo có, bà không,
| vẫn uống trà chung được!
:::

Alice đề nghị cử một người sang báo cho bà Quennadom biết là xưa nay bà vẫn đúng. Ông Pirrakarr ngẫm nghĩ. Như thế, ông nói, cũng có nghĩa là xưa nay ông vẫn đúng, mà đã đúng thì việc gì phải lội qua sương mù.

Nhưng còn một điều làm hai bạn không yên. Mặt đồng hồ bảy vạch biết chuyện xảy ra trên mặt mười một vạch, mà có ai mách đâu. Muốn hiểu vì sao, phải nhìn vào câu trả lời "có" hay "không" ngay lúc nó đang được làm ra. Vì thế câu hỏi cho ngày mai là: trên mặt đồng hồ có thứ gì đếm được, mà đếm xong là biết có hay không, chẳng cần tìm một số chính phương nào?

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
| Luật tương hỗ | Cái bảng tự soi gương | Đổi câu hỏi này thành câu hỏi kia |
| Cả hai cùng dư 3 | Những vòng tròn trong bảng | Trường hợp duy nhất hai câu trả lời trái nhau |
| Tách, lật, đi vòng | Cầu thang từ 383 đi xuống | Trả lời mà không cần tìm số nào |
| Giữ nguyên số ở trên | Chiếc đồng hồ mười hai giờ | Một quy tắc cho mọi số nguyên tố |

## Thử nghĩ xem

1. Số $29$ có là số chính phương trên mặt $43$ vạch không? Nếu $29$ chia bốn dư $3$ thì bước nào của bạn phải đổi?
2. Vì sao hai câu hỏi về $23$ và $47$ phải có hai câu trả lời khác nhau? Câu nào nhìn ra ngay được?
3. Với những số nguyên tố $p$ nào thì $5$ là số chính phương? Vì sao ở đây chỉ cần đồng hồ năm giờ, còn với $3$ phải cần mười hai giờ?

::: {.answers}
**Lời giải.** 1. Không. Số $29$ chia bốn dư $1$, nên ta được phép hỏi về $43$ trên mặt $29$ vạch. Nó dừng ở $14=2\cdot7$. Ở đó $2$ không phải số chính phương vì $29$ chia tám dư $5$, còn $7$ thì phải, vì $6\cdot6=7+29$. Không nhân với có là không. Nếu cả hai số đều dư $3$ thì ngay ở bước đầu, câu trả lời phải đổi ngược. 2. Cả hai số chia bốn đều dư $3$. Trên mặt $23$ vạch, số $47$ dừng ở $1$, và đó là số chính phương. Vậy $23$ không phải số chính phương trên mặt $47$ vạch. 3. Với những $p$ chia năm dư $1$ hoặc $4$. Số $5$ chia bốn dư $1$, nên lật ngược lúc nào câu trả lời cũng giữ nguyên, và $p$ chia bốn dư bao nhiêu không còn quan trọng nữa.
:::

## Ghi chú lịch sử

**Một năm bị giày vò.** Tháng 3 năm 1795, Carl Friedrich Gauss tìm ra luật này nhờ thử với các con số, giống như Alice và Oliver. Có bảng số rồi, ông vẫn chưa yên. Về sau ông viết: "Suốt một năm trời, định lý này giày vò tôi và ngốn hết sức lực của tôi." Ngày 8 tháng 4 năm 1796 ông có được chứng minh, khi mới mười tám tuổi. Ông gọi luật này là định lý vàng, cả đời quay lại với nó, và công bố sáu chứng minh. Những người khác tiếp tục, và một danh sách trên mạng đã đếm được $266$. Một luật nối hai mặt đồng hồ chẳng hề biết nhau thì khó để cho ai ngồi yên.

*Nguồn: bài điểm sách bản tiếng Anh của "Disquisitiones Arithmeticae", Canadian Mathematical Bulletin; Warnock, "Investigating Proofs of the Quadratic Reciprocity Law", Georgia College; S. Wright, "Quadratic Residues and Non-Residues: Selected Topics", arXiv 1408.0235.*

**Người để lại ký hiệu.** Euler đã gặp luật này từ trước, và năm 1785 Adrien-Marie Legendre phát biểu nó theo dạng ta dùng ngày nay. Ông cũng nghĩ ra ký hiệu để nói luật ấy cho thật gọn. Nhưng chứng minh của ông có một lỗ hổng: ở một chỗ ông cần đến những số nguyên tố thuộc một loại nhất định, không chỉ ra được là có những số như thế, và chính ông cũng thừa nhận điều ấy. Vậy nên ký hiệu mang tên ông, còn chứng minh đầy đủ đầu tiên thuộc về một chàng trai mười tám tuổi. Nhớ chuyện này thì khi nhìn cái bảng có những vòng tròn, ta sẽ cẩn thận hơn: bảng đúng hết, mà vẫn chưa phải là chứng minh.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Adrien-Marie Legendre", MacTutor; S. Wright, sách đã dẫn.*
